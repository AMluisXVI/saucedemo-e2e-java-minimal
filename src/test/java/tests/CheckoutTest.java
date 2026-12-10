package tests;

import org.testng.Assert;
import org.testng.annotations.DataProvider;
import org.testng.annotations.Test;

import pages.CartPage;
import pages.CheckoutPage;
import pages.LoginPage;
import pages.ProductsPage;

/**
 * Los dos casos de uso de la tarea. Cada test corre una vez por fila de su @DataProvider,
 * y testng.xml corre todo en Chrome y en Firefox: 4 ejecuciones x 2 navegadores = 8 tests.
 */
public class CheckoutTest extends BaseTest {

    /** Datos de prueba para UC-1: un producto por fila. Para probar otro producto, agrega una fila. */
    @DataProvider(name = "oneProduct")
    public Object[][] oneProduct() {
        return new Object[][] {
                {"Sauce Labs Backpack"},
                {"Sauce Labs Fleece Jacket"}
        };
    }

    /** Datos de prueba para UC-2: dos productos por fila. */
    @DataProvider(name = "twoProducts")
    public Object[][] twoProducts() {
        return new Object[][] {
                {"Sauce Labs Backpack", "Sauce Labs Bike Light"},
                {"Sauce Labs Bolt T-Shirt", "Sauce Labs Onesie"}
        };
    }

    /** UC-1: iniciar sesión, agregar un producto, revisar el carrito, llenar el formulario y terminar la compra. */
    @Test(dataProvider = "oneProduct", description = "UC-1: checkout with one item")
    public void checkoutOneItem(String product) {
        // Cada método de página devuelve la siguiente página, así el test se lee como el recorrido del usuario por el sitio
        ProductsPage productsPage = new LoginPage(driver).login("standard_user", "secret_sauce");
        // Assert = una comprobación. Si no se cumple, el test falla y muestra el mensaje.
        Assert.assertEquals(productsPage.getTitle(), "Products");

        productsPage.addToCart(product);
        CartPage cartPage = productsPage.goToCart();
        Assert.assertTrue(cartPage.getProductNames().contains(product), product + " is not in the cart");

        CheckoutPage checkoutPage = cartPage.checkout();
        checkoutPage.fillInformation("John", "Doe", "12345");
        checkoutPage.finish();
        Assert.assertEquals(checkoutPage.getSuccessMessage(), "Thank you for your order!");
    }

    /** UC-2: el mismo flujo con dos productos, más una comprobación de que el total es la suma de ambos precios. */
    @Test(dataProvider = "twoProducts", description = "UC-2: checkout with two items")
    public void checkoutTwoItems(String firstProduct, String secondProduct) {
        ProductsPage productsPage = new LoginPage(driver).login("standard_user", "secret_sauce");
        Assert.assertEquals(productsPage.getTitle(), "Products");

        // Primero lee los dos precios en el catálogo, para compararlos luego con el total
        double expectedTotal = productsPage.getPrice(firstProduct) + productsPage.getPrice(secondProduct);
        productsPage.addToCart(firstProduct);
        productsPage.addToCart(secondProduct);

        CartPage cartPage = productsPage.goToCart();
        Assert.assertTrue(cartPage.getProductNames().contains(firstProduct), firstProduct + " is not in the cart");
        Assert.assertTrue(cartPage.getProductNames().contains(secondProduct), secondProduct + " is not in the cart");

        CheckoutPage checkoutPage = cartPage.checkout();
        checkoutPage.fillInformation("Jane", "Smith", "54321");

        // "Item total" es el precio antes de impuestos, así que debe ser igual a la suma de los dos productos.
        // 0.01 es la diferencia permitida, porque double puede desviarse un poquito (7.99 + 49.99 = 57.980000000000004).
        Assert.assertEquals(checkoutPage.getItemTotal(), expectedTotal, 0.01, "Item total is not the sum of the product prices");

        checkoutPage.finish();
        Assert.assertEquals(checkoutPage.getSuccessMessage(), "Thank you for your order!");
    }
}
