package tests;

import org.testng.Assert;
import org.testng.annotations.DataProvider;
import org.testng.annotations.Test;

import pages.CartPage;
import pages.CheckoutPage;
import pages.LoginPage;
import pages.ProductsPage;

/**
 * The two use cases of the task. Each test runs once per row of its @DataProvider,
 * and testng.xml runs everything in Chrome and in Firefox: 4 runs x 2 browsers = 8 tests.
 */
public class CheckoutTest extends BaseTest {

    /** Test data for UC-1: one product per row. To test another product, add a row. */
    @DataProvider(name = "oneProduct")
    public Object[][] oneProduct() {
        return new Object[][] {
                {"Sauce Labs Backpack"},
                {"Sauce Labs Fleece Jacket"}
        };
    }

    /** Test data for UC-2: two products per row. */
    @DataProvider(name = "twoProducts")
    public Object[][] twoProducts() {
        return new Object[][] {
                {"Sauce Labs Backpack", "Sauce Labs Bike Light"},
                {"Sauce Labs Bolt T-Shirt", "Sauce Labs Onesie"}
        };
    }

    /** UC-1: log in, add one product, check the cart, fill in the form and finish the order. */
    @Test(dataProvider = "oneProduct", description = "UC-1: checkout with one item")
    public void checkoutOneItem(String product) {
        // Each page method returns the next page, so the test reads like the user's path through the site
        ProductsPage productsPage = new LoginPage(driver).login("standard_user", "secret_sauce");
        // Assert = a check. If it is not true, the test fails and shows the message.
        Assert.assertEquals(productsPage.getTitle(), "Products");

        productsPage.addToCart(product);
        CartPage cartPage = productsPage.goToCart();
        Assert.assertTrue(cartPage.getProductNames().contains(product), product + " is not in the cart");

        CheckoutPage checkoutPage = cartPage.checkout();
        checkoutPage.fillInformation("John", "Doe", "12345");
        checkoutPage.finish();
        Assert.assertEquals(checkoutPage.getSuccessMessage(), "Thank you for your order!");
    }

    /** UC-2: the same flow with two products, plus a check that the price is the sum of both products. */
    @Test(dataProvider = "twoProducts", description = "UC-2: checkout with two items")
    public void checkoutTwoItems(String firstProduct, String secondProduct) {
        ProductsPage productsPage = new LoginPage(driver).login("standard_user", "secret_sauce");
        Assert.assertEquals(productsPage.getTitle(), "Products");

        // Read both prices in the catalog first, to compare them with the total later
        double expectedTotal = productsPage.getPrice(firstProduct) + productsPage.getPrice(secondProduct);
        productsPage.addToCart(firstProduct);
        productsPage.addToCart(secondProduct);

        CartPage cartPage = productsPage.goToCart();
        Assert.assertTrue(cartPage.getProductNames().contains(firstProduct), firstProduct + " is not in the cart");
        Assert.assertTrue(cartPage.getProductNames().contains(secondProduct), secondProduct + " is not in the cart");

        CheckoutPage checkoutPage = cartPage.checkout();
        checkoutPage.fillInformation("Jane", "Smith", "54321");

        // "Item total" is the price before tax, so it must equal the sum of both products.
        // 0.01 is the allowed difference, because double can be a tiny bit off (7.99 + 49.99 = 57.980000000000004).
        Assert.assertEquals(checkoutPage.getItemTotal(), expectedTotal, 0.01, "Item total is not the sum of the product prices");

        checkoutPage.finish();
        Assert.assertEquals(checkoutPage.getSuccessMessage(), "Thank you for your order!");
    }
}
