package pages;

import java.util.ArrayList;
import java.util.List;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;

/** Page Object for the cart page. */
public class CartPage {

    private WebDriver driver;

    // ".inventory_item_name" matches the name of every product in the cart, so it can find several elements.
    private By productNames = By.cssSelector(".inventory_item_name");
    private By checkoutButton = By.cssSelector("#checkout");

    public CartPage(WebDriver driver) {
        this.driver = driver;
    }

    /** Returns the names of all products in the cart, so the test can check them. */
    public List<String> getProductNames() {
        List<String> names = new ArrayList<>();
        // findElements (with an "s") returns a list with every element that matches
        for (WebElement element : driver.findElements(productNames)) {
            names.add(element.getText());
        }
        return names;
    }

    /** Clicks Checkout. Returns the next page: the checkout steps. */
    public CheckoutPage checkout() {
        driver.findElement(checkoutButton).click();
        return new CheckoutPage(driver);
    }
}
