<div align="center">

<img src=".github/readme/header.svg" width="100%" alt="SauceDemo checkout tests, minimal version (Java + Selenium + TestNG)"/>

![Java](https://img.shields.io/badge/Java-17-E76F00?style=flat-square&logo=openjdk&logoColor=E76F00&labelColor=000000) ![Selenium](https://img.shields.io/badge/Selenium-WebDriver_4-43B02A?style=flat-square&logo=selenium&logoColor=43B02A&labelColor=000000) ![TestNG](https://img.shields.io/badge/TestNG-DataProvider-ffb86c?style=flat-square&labelColor=000000) ![Browsers](https://img.shields.io/badge/Chrome_+_Firefox-parallel-58a6ff?style=flat-square&labelColor=000000) ![Allure](https://img.shields.io/badge/Allure-8%2F8_passed-39d353?style=flat-square&labelColor=000000)

</div>

Automated UI tests for [saucedemo.com](https://www.saucedemo.com/) written in Java with Selenium WebDriver and TestNG. They run in **Chrome and Firefox at the same time** and produce an Allure report.

**Highlights:** 2 use cases × 2 data rows × 2 browsers = 8 tests · Page Object Model · TestNG `@DataProvider` · CSS and XPath locators · Allure report · [documentation (PDF, Spanish)](docs/Documentacion-SauceDemo-Junior.pdf).

> This is the **minimal version**. The full version, with Cucumber (BDD), Log4j2 and more design patterns: [saucedemo-e2e-java](https://github.com/AMluisXVI/saucedemo-e2e-java).

<a id="test-cases"></a>
<img src=".github/readme/s01.svg" width="100%" alt="Test cases"/>


| Test | Steps |
|---|---|
| **UC-1** `checkoutOneItem` | Log in as `standard_user`, add one product, check it is in the cart, fill in First Name, Last Name and Zip, finish, check "Thank you for your order!" |
| **UC-2** `checkoutTwoItems` | Same flow with two products. It also checks that both are in the cart and that the **item total equals the sum of both product prices** |

The product names come from a TestNG `@DataProvider`, so each test runs with 2 data rows: 4 runs × 2 browsers = 8 tests, all passing in the last Allure report.

Locators use **CSS selectors** (for example `#user-name`, `.shopping_cart_link`) and **XPath** (for example the product card found by the product name).

<a id="project-structure"></a>
<img src=".github/readme/s02.svg" width="100%" alt="Project structure"/>


```
├── pom.xml                  # libraries and plugins
├── testng.xml               # Chrome and Firefox in parallel
├── docs/                    # documentation (PDF, Spanish) and its source
└── src/test
    ├── java
    │   ├── pages            # Page Object Model: one class per page
    │   │   ├── LoginPage.java
    │   │   ├── ProductsPage.java
    │   │   ├── CartPage.java
    │   │   └── CheckoutPage.java
    │   └── tests
    │       ├── BaseTest.java       # opens the browser before each test and closes it after
    │       └── CheckoutTest.java   # UC-1 and UC-2
    └── resources/allure.properties
```

<a id="run-locally"></a>
<img src=".github/readme/s03.svg" width="100%" alt="Run locally"/>


**Requirements:** JDK 17 or newer, Maven 3.9+, Google Chrome and Mozilla Firefox. You don't need to download chromedriver or geckodriver: Selenium Manager downloads the right one for each browser.

```bash
mvn clean test
```

`testng.xml` has one block per browser, and `parallel="tests"` runs both blocks at the same time.

<a id="allure-report"></a>
<img src=".github/readme/s04.svg" width="100%" alt="Allure report"/>


```bash
mvn allure:serve     # build the report and open it in the browser
mvn allure:report    # static report in target/site/allure-maven-plugin/index.html
```

The first time, Maven downloads the Allure tool. In the *Suites* tab the tests are grouped by browser (Chrome / Firefox).

| Overview | Test detail |
|---|---|
| ![Allure overview](docs/source/img/overview.png) | ![Allure test detail](docs/source/img/test.png) |

<a id="documentation"></a>
<img src=".github/readme/s05.svg" width="100%" alt="Documentation"/>


[`docs/Documentacion-SauceDemo-Junior.pdf`](docs/Documentacion-SauceDemo-Junior.pdf) explains the task, the code and how to run it (in Spanish). Its source is in `docs/source/`.

<br>

<div align="center">

<a href="https://github.com/AMluisXVI"><img src="https://img.shields.io/badge/MORE_PROJECTS-000000?style=flat-square&logo=github&logoColor=e6edf3"/></a>
<a href="https://amluisxvi.github.io"><img src="https://img.shields.io/badge/PORTFOLIO-000000?style=flat-square&logo=googlechrome&logoColor=ffb86c"/></a>
<a href="https://www.linkedin.com/in/amluis16/"><img src="https://img.shields.io/badge/LINKEDIN-000000?style=flat-square&logo=linkedin&logoColor=58a6ff"/></a>

<br><br>
<img src=".github/readme/footer.svg" width="100%"/>

</div>
