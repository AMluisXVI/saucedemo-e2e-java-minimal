<div align="center">

<img src=".github/readme/header.svg" width="100%" alt="Tests de checkout de SauceDemo, versión mínima (Java + Selenium + TestNG)"/>

![Java](https://img.shields.io/badge/Java-17-E76F00?style=flat-square&logo=openjdk&logoColor=E76F00&labelColor=000000) ![Selenium](https://img.shields.io/badge/Selenium-WebDriver_4-43B02A?style=flat-square&logo=selenium&logoColor=43B02A&labelColor=000000) ![TestNG](https://img.shields.io/badge/TestNG-DataProvider-ffb86c?style=flat-square&labelColor=000000) ![Browsers](https://img.shields.io/badge/Chrome_+_Firefox-parallel-58a6ff?style=flat-square&labelColor=000000) ![Allure](https://img.shields.io/badge/Allure-8%2F8_passed-39d353?style=flat-square&labelColor=000000)

</div>

Tests automatizados de interfaz para [saucedemo.com](https://www.saucedemo.com/), escritos en Java con Selenium WebDriver y TestNG. Corren en **Chrome y Firefox al mismo tiempo** y generan un reporte de Allure.

**Lo principal:** 2 casos de uso × 2 filas de datos × 2 navegadores = 8 tests · Page Object Model · `@DataProvider` de TestNG · localizadores CSS y XPath · reporte de Allure.

> Esta es la **versión mínima**. La versión completa, con Cucumber (BDD), Log4j2 y más patrones de diseño: [saucedemo-e2e-java](https://github.com/AMluisXVI/saucedemo-e2e-java).

<a id="test-cases"></a>
<img src=".github/readme/s01.svg" width="100%" alt="Casos de prueba"/>


| Test | Pasos |
|---|---|
| **UC-1** `checkoutOneItem` | Inicia sesión como `standard_user`, agrega un producto, comprueba que está en el carrito, llena First Name, Last Name y Zip, termina y comprueba "Thank you for your order!" |
| **UC-2** `checkoutTwoItems` | El mismo flujo con dos productos. Además comprueba que los dos están en el carrito y que el **item total es igual a la suma de los precios de ambos productos** |

Los nombres de los productos vienen de un `@DataProvider` de TestNG, así que cada test corre con 2 filas de datos: 4 ejecuciones × 2 navegadores = 8 tests, todos en verde en el último reporte de Allure.

Los localizadores usan **selectores CSS** (por ejemplo `#user-name`, `.shopping_cart_link`) y **XPath** (por ejemplo, la tarjeta del producto encontrada por su nombre).

<a id="project-structure"></a>
<img src=".github/readme/s02.svg" width="100%" alt="Estructura del proyecto"/>


```
├── pom.xml                  # librerías y plugins
├── testng.xml               # Chrome y Firefox en paralelo
└── src/test
    ├── java
    │   ├── pages            # Page Object Model: una clase por página
    │   │   ├── LoginPage.java
    │   │   ├── ProductsPage.java
    │   │   ├── CartPage.java
    │   │   └── CheckoutPage.java
    │   └── tests
    │       ├── BaseTest.java       # abre el navegador antes de cada test y lo cierra después
    │       └── CheckoutTest.java   # UC-1 y UC-2
    └── resources/allure.properties
```

<a id="run-locally"></a>
<img src=".github/readme/s03.svg" width="100%" alt="Ejecutar en local"/>


**Requisitos:** JDK 17 o superior, Maven 3.9+, Google Chrome y Mozilla Firefox. No hace falta descargar chromedriver ni geckodriver: Selenium Manager descarga el correcto para cada navegador.

```bash
mvn clean test
```

`testng.xml` tiene un bloque por navegador, y `parallel="tests"` corre los dos bloques al mismo tiempo.

<a id="allure-report"></a>
<img src=".github/readme/s04.svg" width="100%" alt="Reporte de Allure"/>


```bash
mvn allure:serve     # genera el reporte y lo abre en el navegador
mvn allure:report    # reporte estático en target/site/allure-maven-plugin/index.html
```

La primera vez, Maven descarga la herramienta de Allure. En la pestaña *Suites* los tests aparecen agrupados por navegador (Chrome / Firefox).

| Resumen | Detalle de un test |
|---|---|
| ![Resumen de Allure](.github/readme/overview.png) | ![Detalle de un test en Allure](.github/readme/test.png) |

<br>

<div align="center">

<a href="https://github.com/AMluisXVI"><img src="https://img.shields.io/badge/MORE_PROJECTS-000000?style=flat-square&logo=github&logoColor=e6edf3"/></a>
<a href="https://amluisxvi.github.io"><img src="https://img.shields.io/badge/PORTFOLIO-000000?style=flat-square&logo=googlechrome&logoColor=ffb86c"/></a>
<a href="https://www.linkedin.com/in/amluis16/"><img src="https://img.shields.io/badge/LINKEDIN-000000?style=flat-square&logo=linkedin&logoColor=58a6ff"/></a>

<br><br>
<img src=".github/readme/footer.svg" width="100%"/>

</div>
