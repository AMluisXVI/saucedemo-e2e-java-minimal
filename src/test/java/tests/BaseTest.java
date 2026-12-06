package tests;

import java.time.Duration;
import java.util.HashMap;
import java.util.Map;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.firefox.FirefoxDriver;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Optional;
import org.testng.annotations.Parameters;

/**
 * Parent class of the tests. It opens a new browser before each test and closes it after,
 * so every test starts clean and no test depends on another one.
 */
public class BaseTest {

    // protected: the test classes that extend BaseTest can use it
    protected WebDriver driver;

    /**
     * Runs before each test method (@BeforeMethod).
     * The browser name comes from testng.xml (@Parameters). If there is none, for example when the test
     * is started from the IDE, @Optional uses "chrome".
     * Each <test> block in testng.xml gets its own test object, so Chrome and Firefox do not share this driver.
     */
    @BeforeMethod
    @Parameters("browser")
    public void setUp(@Optional("chrome") String browser) {
        if (browser.equals("firefox")) {
            driver = new FirefoxDriver();
        } else {
            driver = new ChromeDriver(chromeOptions());
        }
        driver.manage().window().maximize();
        // Implicit wait: when an element is not on the page yet, Selenium keeps looking for up to 10 seconds
        driver.manage().timeouts().implicitlyWait(Duration.ofSeconds(10));
        driver.get("https://www.saucedemo.com/");
    }

    /** Runs after each test method (@AfterMethod), even when the test failed: closes the browser. */
    @AfterMethod
    public void tearDown() {
        // driver is null if the browser could not start
        if (driver != null) {
            driver.quit();
        }
    }

    // Without this, Chrome shows a "change your password" popup after login that blocks the clicks
    private ChromeOptions chromeOptions() {
        Map<String, Object> prefs = new HashMap<>();
        prefs.put("credentials_enable_service", false);
        prefs.put("profile.password_manager_enabled", false);
        prefs.put("profile.password_manager_leak_detection", false);
        ChromeOptions options = new ChromeOptions();
        options.setExperimentalOption("prefs", prefs);
        return options;
    }
}
