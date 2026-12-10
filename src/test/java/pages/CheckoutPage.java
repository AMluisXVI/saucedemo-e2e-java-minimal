package pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/**
 * Page Object de los tres pasos del checkout: el formulario de datos, el resumen con los precios
 * y la página final de "Thank you". Son pequeños, así que basta con una sola clase.
 */
public class CheckoutPage {

    private WebDriver driver;

    // Paso 1: formulario de datos (selectores CSS por id)
    private By firstNameField = By.cssSelector("#first-name");
    private By lastNameField = By.cssSelector("#last-name");
    private By zipField = By.cssSelector("#postal-code");
    private By continueButton = By.cssSelector("#continue");

    // Paso 2: resumen. "Item total" es la suma de los productos antes de impuestos.
    private By itemTotal = By.cssSelector(".summary_subtotal_label");
    private By finishButton = By.xpath("//button[@id='finish']");

    // Paso 3: el mensaje final (XPath por etiqueta y clase)
    private By successMessage = By.xpath("//h2[@class='complete-header']");

    public CheckoutPage(WebDriver driver) {
        this.driver = driver;
    }

    /** Llena nombre, apellido y código postal, y hace clic en Continue para ir al resumen. */
    public void fillInformation(String firstName, String lastName, String zip) {
        driver.findElement(firstNameField).sendKeys(firstName);
        driver.findElement(lastNameField).sendKeys(lastName);
        driver.findElement(zipField).sendKeys(zip);
        driver.findElement(continueButton).click();
    }

    /** Lee "Item total: $39.98" y devuelve solo el número: 39.98. */
    public double getItemTotal() {
        String text = driver.findElement(itemTotal).getText();
        return Double.parseDouble(text.replace("Item total: $", ""));
    }

    /** Hace clic en Finish para completar la compra. */
    public void finish() {
        driver.findElement(finishButton).click();
    }

    /** Devuelve el título de la última página. Tras una compra correcta es "Thank you for your order!". */
    public String getSuccessMessage() {
        return driver.findElement(successMessage).getText();
    }
}
