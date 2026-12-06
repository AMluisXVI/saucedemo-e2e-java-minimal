package pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/**
 * Page Object for the login page (the first page of the site).
 * A Page Object keeps the locators and actions of one page together, so the tests never touch locators.
 */
public class LoginPage {

    // The browser this page works in. It comes from the test.
    private WebDriver driver;

    // Locators: how Selenium finds each element. "#user-name" is a CSS selector meaning "the element with id user-name".
    private By usernameField = By.cssSelector("#user-name");
    private By passwordField = By.cssSelector("#password");
    private By loginButton = By.cssSelector("#login-button");

    public LoginPage(WebDriver driver) {
        this.driver = driver;
    }

    /** Types the username and password and clicks Login. Returns the next page: the products page. */
    public ProductsPage login(String username, String password) {
        driver.findElement(usernameField).sendKeys(username);
        driver.findElement(passwordField).sendKeys(password);
        driver.findElement(loginButton).click();
        return new ProductsPage(driver);
    }
}
