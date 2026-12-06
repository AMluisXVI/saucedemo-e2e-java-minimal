# SauceDemo Checkout Tests

Automated UI tests for <https://www.saucedemo.com/> written in Java with Selenium WebDriver and TestNG. They run in **Chrome and Firefox at the same time**.

> This is the minimal version. The full version, with Cucumber (BDD), Log4j2 and more design patterns: <https://github.com/AMluisXVI/saucedemo-e2e-java>

## What is tested

| Test | Steps |
|---|---|
| **UC-1** `checkoutOneItem` | Log in as `standard_user`, add one product, check it is in the cart, fill in First Name, Last Name and Zip, finish, check "Thank you for your order!" |
| **UC-2** `checkoutTwoItems` | Same flow with two products. It also checks that both are in the cart and that the **Item total equals the sum of both product prices** |

The product names come from a TestNG `@DataProvider`, so each test runs with 2 data rows. 4 runs × 2 browsers = 8 tests.

## Requirements

- JDK 17 or newer
- Maven 3.9+
- Google Chrome and Mozilla Firefox

You don't need to download chromedriver or geckodriver: Selenium Manager downloads the right one for each browser.

## Run the tests

```bash
mvn clean test
```

`testng.xml` has one block per browser, and `parallel="tests"` runs both blocks at the same time.

## Allure report

The results are saved in `target/allure-results`. To build the report and open it in the browser:

```bash
mvn allure:serve
```

Or build it into `target/site/allure-maven-plugin/index.html`:

```bash
mvn allure:report
```

The first time, Maven downloads the Allure tool. In the *Suites* tab the tests are grouped by browser (Chrome / Firefox).

## Project structure

```
├── pom.xml                  libraries and plugins
├── testng.xml               Chrome and Firefox in parallel
└── src/test
    ├── java
    │   ├── pages            Page Object Model: one class per page
    │   │   ├── LoginPage.java
    │   │   ├── ProductsPage.java
    │   │   ├── CartPage.java
    │   │   └── CheckoutPage.java
    │   └── tests
    │       ├── BaseTest.java       opens the browser before each test and closes it after
    │       └── CheckoutTest.java   UC-1 and UC-2
    └── resources/allure.properties
```

Locators use **CSS selectors** (for example `#user-name`, `.shopping_cart_link`) and **XPath** (for example the product card found by the product name).
