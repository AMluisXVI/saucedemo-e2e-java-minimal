package pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/**
 * Page Object for the three checkout steps: the information form, the overview with the prices,
 * and the final "Thank you" page. They are small, so one class is enough.
 */
public class CheckoutPage {

    private WebDriver driver;

    // Step 1: information form (CSS selectors by id)
    private By firstNameField = By.cssSelector("#first-name");
    private By lastNameField = By.cssSelector("#last-name");
    private By zipField = By.cssSelector("#postal-code");
    private By continueButton = By.cssSelector("#continue");

    // Step 2: overview. "Item total" is the sum of the products before tax.
    private By itemTotal = By.cssSelector(".summary_subtotal_label");
    private By finishButton = By.xpath("//button[@id='finish']");

    // Step 3: the final message (XPath by tag and class)
    private By successMessage = By.xpath("//h2[@class='complete-header']");

    public CheckoutPage(WebDriver driver) {
        this.driver = driver;
    }

    /** Fills in first name, last name and zip code, then clicks Continue to go to the overview. */
    public void fillInformation(String firstName, String lastName, String zip) {
        driver.findElement(firstNameField).sendKeys(firstName);
        driver.findElement(lastNameField).sendKeys(lastName);
        driver.findElement(zipField).sendKeys(zip);
        driver.findElement(continueButton).click();
    }

    /** Reads "Item total: $39.98" and returns only the number: 39.98. */
    public double getItemTotal() {
        String text = driver.findElement(itemTotal).getText();
        return Double.parseDouble(text.replace("Item total: $", ""));
    }

    /** Clicks Finish to complete the order. */
    public void finish() {
        driver.findElement(finishButton).click();
    }

    /** Returns the title of the last page. After a good order it is "Thank you for your order!". */
    public String getSuccessMessage() {
        return driver.findElement(successMessage).getText();
    }
}
