package pages;

import java.time.Duration;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/** Page Object de la página de productos (el catálogo que aparece tras el login). */
public class ProductsPage {

    private WebDriver driver;

    // Selectores CSS. Un punto significa "el elemento con esta clase".
    private By title = By.cssSelector(".title");
    private By cartLink = By.cssSelector(".shopping_cart_link");

    // Plantillas XPath. %s se reemplaza por el nombre del producto, así un solo localizador sirve para todos.
    // Buscan el nombre del producto, suben a su tarjeta (ancestor) y luego bajan al botón o al precio.
    // Aquí se usa XPath porque CSS no puede encontrar un elemento por su texto visible.
    private String addButtonXpath = "//div[text()='%s']/ancestor::div[@class='inventory_item']//button";
    private String priceXpath = "//div[text()='%s']/ancestor::div[@class='inventory_item']//div[@class='inventory_item_price']";

    public ProductsPage(WebDriver driver) {
        this.driver = driver;
    }

    /** Devuelve el título de la página. Tras un login correcto es "Products". */
    public String getTitle() {
        return driver.findElement(title).getText();
    }

    /** Hace clic en "Add to cart" en la tarjeta del producto indicado. */
    public void addToCart(String productName) {
        driver.findElement(By.xpath(String.format(addButtonXpath, productName))).click();
    }

    /** Lee el precio del producto indicado, por ejemplo "$29.99", y lo devuelve como número: 29.99. */
    public double getPrice(String productName) {
        String price = driver.findElement(By.xpath(String.format(priceXpath, productName))).getText();
        return Double.parseDouble(price.replace("$", ""));
    }

    /** Hace clic en el ícono del carrito (arriba a la derecha). Devuelve la siguiente página: el carrito. */
    public CartPage goToCart() {
        driver.findElement(cartLink).click();
        // Espera a la página del carrito: el catálogo también tiene ".inventory_item_name", y leer antes de tiempo da elementos obsoletos (stale)
        new WebDriverWait(driver, Duration.ofSeconds(5)).until(ExpectedConditions.urlContains("cart.html"));
        return new CartPage(driver);
    }
}
