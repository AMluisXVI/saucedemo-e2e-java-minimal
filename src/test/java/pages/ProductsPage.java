package pages;

import java.time.Duration;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/** Page Object for the products page (the catalog shown after login). */
public class ProductsPage {

    private WebDriver driver;

    // CSS selectors. A dot means "the element with this class".
    private By title = By.cssSelector(".title");
    private By cartLink = By.cssSelector(".shopping_cart_link");

    // XPath templates. %s is replaced by the product name, so one locator works for every product.
    // They find the product name, go up to its card (ancestor) and then down to the button or the price.
    // XPath is used here because CSS cannot find an element by its visible text.
    private String addButtonXpath = "//div[text()='%s']/ancestor::div[@class='inventory_item']//button";
    private String priceXpath = "//div[text()='%s']/ancestor::div[@class='inventory_item']//div[@class='inventory_item_price']";

    public ProductsPage(WebDriver driver) {
        this.driver = driver;
    }

    /** Returns the page title. After a good login it is "Products". */
    public String getTitle() {
        return driver.findElement(title).getText();
    }

    /** Clicks "Add to cart" on the card of the given product. */
    public void addToCart(String productName) {
        driver.findElement(By.xpath(String.format(addButtonXpath, productName))).click();
    }

    /** Reads the price of the given product, for example "$29.99", and returns it as a number: 29.99. */
    public double getPrice(String productName) {
        String price = driver.findElement(By.xpath(String.format(priceXpath, productName))).getText();
        return Double.parseDouble(price.replace("$", ""));
    }

    /** Clicks the cart icon at the top right. Returns the next page: the cart. */
    public CartPage goToCart() {
        driver.findElement(cartLink).click();
        // Wait for the cart page: the catalog also has ".inventory_item_name", so reading too early gets stale elements
        new WebDriverWait(driver, Duration.ofSeconds(5)).until(ExpectedConditions.urlContains("cart.html"));
        return new CartPage(driver);
    }
}
