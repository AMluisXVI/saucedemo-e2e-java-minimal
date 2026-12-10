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
 * Clase padre de los tests. Abre un navegador nuevo antes de cada test y lo cierra después,
 * así cada test empieza limpio y ninguno depende de otro.
 */
public class BaseTest {

    // protected: las clases de test que extienden BaseTest pueden usarlo
    protected WebDriver driver;

    /**
     * Se ejecuta antes de cada método de test (@BeforeMethod).
     * El nombre del navegador viene de testng.xml (@Parameters). Si no hay, por ejemplo cuando el test
     * se lanza desde el IDE, @Optional usa "chrome".
     * Cada bloque <test> de testng.xml tiene su propio objeto de test, así Chrome y Firefox no comparten este driver.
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
        // Espera implícita: si un elemento aún no está en la página, Selenium lo sigue buscando hasta 10 segundos
        driver.manage().timeouts().implicitlyWait(Duration.ofSeconds(10));
        driver.get("https://www.saucedemo.com/");
    }

    /** Se ejecuta después de cada método de test (@AfterMethod), aunque el test falle: cierra el navegador. */
    @AfterMethod
    public void tearDown() {
        // driver es null si el navegador no pudo arrancar
        if (driver != null) {
            driver.quit();
        }
    }

    // Sin esto, Chrome muestra tras el login un aviso de "cambia tu contraseña" que bloquea los clics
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
