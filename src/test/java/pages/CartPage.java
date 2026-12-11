package pages;

import java.time.Duration;
import java.util.ArrayList;
import java.util.List;

import org.openqa.selenium.By;
import org.openqa.selenium.StaleElementReferenceException;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.WebDriverWait;

/** Page Object de la página del carrito. */
public class CartPage {

    private WebDriver driver;

    // ".inventory_item_name" coincide con el nombre de cada producto del carrito, así que puede encontrar varios elementos.
    private By productNames = By.cssSelector(".inventory_item_name");
    private By checkoutButton = By.cssSelector("#checkout");

    public CartPage(WebDriver driver) {
        this.driver = driver;
    }

    /**
     * Devuelve los nombres de todos los productos del carrito, para que el test los compruebe.
     * SauceDemo es una aplicación React: al pasar del catálogo al carrito la URL cambia antes de que
     * la página termine de redibujarse, así que un elemento leído en ese momento puede desaparecer
     * (StaleElementReferenceException). Por eso la lectura va dentro de una espera explícita que
     * ignora ese error: si un elemento quedó obsoleto, vuelve a buscar todos con el localizador y lee de nuevo.
     */
    public List<String> getProductNames() {
        WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(10));
        wait.ignoring(StaleElementReferenceException.class);
        return wait.until(d -> {
            // El botón Checkout solo existe en el carrito: si aún no está, la página no terminó de cargar (null = seguir esperando)
            if (d.findElements(checkoutButton).isEmpty()) {
                return null;
            }
            List<String> names = new ArrayList<>();
            // findElements (con "s") devuelve una lista con todos los elementos que coinciden.
            // Se busca de nuevo en cada intento, nunca se guardan WebElements viejos.
            for (WebElement element : d.findElements(productNames)) {
                names.add(element.getText());
            }
            return names;
        });
    }

    /** Hace clic en Checkout. Devuelve la siguiente página: los pasos del checkout. */
    public CheckoutPage checkout() {
        driver.findElement(checkoutButton).click();
        return new CheckoutPage(driver);
    }
}
