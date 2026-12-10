package pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/**
 * Page Object de la página de login (la primera página del sitio).
 * Un Page Object junta los localizadores y las acciones de una página, así los tests nunca tocan localizadores.
 */
public class LoginPage {

    // El navegador en el que trabaja esta página. Viene del test.
    private WebDriver driver;

    // Localizadores: cómo encuentra Selenium cada elemento. "#user-name" es un selector CSS que significa "el elemento con id user-name".
    private By usernameField = By.cssSelector("#user-name");
    private By passwordField = By.cssSelector("#password");
    private By loginButton = By.cssSelector("#login-button");

    public LoginPage(WebDriver driver) {
        this.driver = driver;
    }

    /** Escribe el usuario y la contraseña y hace clic en Login. Devuelve la siguiente página: la de productos. */
    public ProductsPage login(String username, String password) {
        driver.findElement(usernameField).sendKeys(username);
        driver.findElement(passwordField).sendKeys(password);
        driver.findElement(loginButton).click();
        return new ProductsPage(driver);
    }
}
