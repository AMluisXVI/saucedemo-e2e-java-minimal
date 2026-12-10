package pages;

import java.util.ArrayList;
import java.util.List;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;

/** Page Object de la página del carrito. */
public class CartPage {

    private WebDriver driver;

    // ".inventory_item_name" coincide con el nombre de cada producto del carrito, así que puede encontrar varios elementos.
    private By productNames = By.cssSelector(".inventory_item_name");
    private By checkoutButton = By.cssSelector("#checkout");

    public CartPage(WebDriver driver) {
        this.driver = driver;
    }

    /** Devuelve los nombres de todos los productos del carrito, para que el test los compruebe. */
    public List<String> getProductNames() {
        List<String> names = new ArrayList<>();
        // findElements (con "s") devuelve una lista con todos los elementos que coinciden
        for (WebElement element : driver.findElements(productNames)) {
            names.add(element.getText());
        }
        return names;
    }

    /** Hace clic en Checkout. Devuelve la siguiente página: los pasos del checkout. */
    public CheckoutPage checkout() {
        driver.findElement(checkoutButton).click();
        return new CheckoutPage(driver);
    }
}
