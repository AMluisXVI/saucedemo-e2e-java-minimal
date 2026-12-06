# (path, language, purpose, [(start snippet, end snippet or None, explanation)], note)
# The line numbers are found by these snippets, so the PDF stays right when the code moves.
# Written for a beginner: short sentences, everyday words, and a "Dilo así" line to say out loud.
P='src/test/java/pages/'
T='src/test/java/tests/'
FILES=[
('A','Construcción y ejecución',[
('pom.xml','xml','Es la <b>lista de la compra</b> del proyecto. Maven la lee para saber qué librerías descargar, para qué versión de Java compilar y cómo lanzar las pruebas.',[
 ('<groupId>com.saucedemo','<version>1.0','El "nombre y apellido" del proyecto: quién lo hace (<b>groupId</b>), cómo se llama (<b>artifactId</b>) y su versión.'),
 ('<maven.compiler.release>','<project.build.sourceEncoding>','El código es para <b>Java 17</b> y los archivos se leen en UTF-8, para que las tildes y los símbolos salgan bien.'),
 ('<artifactId>selenium-java','<version>4.53.0','<b>Selenium</b>: la librería que maneja el navegador. Abre páginas, hace clic, escribe y lee textos.'),
 ('<artifactId>testng','<scope>test','<b>TestNG</b>: ejecuta las pruebas, las corre en paralelo y trae los asserts. <code>scope test</code> significa "solo para pruebas".'),
 ('<artifactId>allure-testng','<scope>test','<b>Allure para TestNG</b>: guarda el resultado de cada prueba en <code>target/allure-results</code>, para crear después el informe.'),
 ('<artifactId>maven-surefire-plugin','</suiteXmlFiles>','<b>Surefire</b> es el plugin que lanza las pruebas con <code>mvn test</code>. Aquí se le dice: "usa testng.xml", que es donde están los dos navegadores.'),
 ('<artifactId>allure-maven','<reportVersion>','El plugin que crea el informe con <code>mvn allure:serve</code> o <code>mvn allure:report</code>. <b>reportVersion</b> es la versión de la herramienta Allure que descarga.'),
],'Solo hay 3 librerías. No hay Cucumber ni librería de log: esta versión usa lo mínimo que pide la tarea.<br><b>Dilo así:</b> «El pom.xml es la lista de librerías: Selenium, TestNG y Allure. Con él, cualquiera ejecuta las pruebas con un solo comando.»'),
('testng.xml','xml','Le dice a TestNG qué ejecutar y cómo. Aquí se cumple el requisito de usar Chrome y Firefox a la vez.',[
 ('<suite name','<suite name','<b>parallel="tests"</b>: cada bloque &lt;test&gt; corre en su propio hilo, al mismo tiempo que el otro. <b>thread-count="2"</b>: dos hilos, uno por navegador.'),
 ('<test name="Chrome">','value="chrome"','Primer bloque: pasa el parámetro <b>browser</b> con el valor <b>chrome</b>.'),
 ('<class name="tests.CheckoutTest"/>',None,'La clase de pruebas que se ejecuta. Es la misma en los dos bloques.'),
 ('<test name="Firefox">','value="firefox"','Segundo bloque: las mismas pruebas, ahora con <b>firefox</b>. No se copia ninguna prueba; solo cambia el valor.'),
],'<b>Dilo así:</b> «testng.xml tiene un bloque por navegador, y parallel="tests" hace que los dos corran a la vez.»'),
('src/test/resources/allure.properties','properties','Una sola línea de ajustes para Allure.',[
 ('allure.results.directory',None,'Guarda los resultados en <code>target/allure-results</code>, dentro de target. Así <code>mvn clean</code> los borra y cada ejecución empieza limpia.'),
],''),
]),
('B','Page Objects: una clase por pantalla',[
(P+'LoginPage.java','java','La pantalla de entrada, la primera de la web. Sabe dónde están el usuario, la contraseña y el botón de Login.',[
 ('private WebDriver driver;',None,'El navegador con el que trabaja la página. Se lo pasa la prueba al crearla.'),
 ('private By usernameField','private By loginButton','Los <b>locators</b>: la "dirección" de cada elemento. <code>#user-name</code> es CSS y significa "el elemento con id user-name". Son <b>private</b>: solo esta clase los usa.'),
 ('public LoginPage(WebDriver','this.driver = driver','El <b>constructor</b>: se ejecuta al hacer <code>new LoginPage(driver)</code> y guarda el navegador.'),
 ('public ProductsPage login(','return new ProductsPage','Escribe usuario y contraseña (<b>sendKeys</b>), hace clic en Login y <b>devuelve la página siguiente</b>: la de productos.'),
],'<b>Dilo así:</b> «LoginPage guarda los locators del login y tiene un método login que me deja en la página de productos.»'),
(P+'ProductsPage.java','java','El catálogo que aparece después del login. Lee el título, añade productos, lee precios y abre el carrito.',[
 ('private By title','private By cartLink','Dos locators CSS. El punto significa "el elemento con esta clase": <code>.title</code> es el título y <code>.shopping_cart_link</code> el icono del carrito.'),
 ('private String addButtonXpath','private String priceXpath','Dos <b>plantillas XPath</b>. <code>%s</code> se cambia por el nombre del producto, así una sola línea sirve para todos. Buscan el nombre, suben a su tarjeta (<b>ancestor</b>) y bajan al botón o al precio. Se usa XPath porque CSS no puede buscar por el texto que se ve.'),
 ('public String getTitle','return driver.findElement(title)','Devuelve el texto del título. Tras un buen login es "Products".'),
 ('public void addToCart','String.format(addButtonXpath','<b>String.format</b> pone el nombre del producto en la plantilla y se hace clic en su botón "Add to cart".'),
 ('public double getPrice','Double.parseDouble','Lee el precio, por ejemplo "$29.99", quita el "$" y lo convierte en número: 29.99.'),
 ('public CartPage goToCart','return new CartPage','Hace clic en el carrito y devuelve la página siguiente.'),
],'<b>Dilo así:</b> «ProductsPage usa CSS para lo fijo y XPath para encontrar un producto por su nombre.»'),
(P+'CartPage.java','java','El carrito. Lee los nombres de los productos que hay y pulsa Checkout.',[
 ('private By productNames','private By checkoutButton','<code>.inventory_item_name</code> encaja con el nombre de <b>cada</b> producto del carrito, así que puede encontrar varios. <code>#checkout</code> es el botón.'),
 ('public List<String> getProductNames','return names','<b>findElements</b> (con "s") devuelve una lista con todos los elementos que encajan. El bucle <b>for</b> saca el texto de cada uno y lo guarda en otra lista.'),
 ('public CheckoutPage checkout()','return new CheckoutPage','Pulsa Checkout y devuelve la página del formulario.'),
],'La página no decide si el carrito está bien: solo dice qué hay. La prueba es la que comprueba.'),
(P+'CheckoutPage.java','java','Los tres últimos pasos de la compra: el formulario, el resumen con precios y el mensaje final. Son pequeños, así que van en una sola clase.',[
 ('private By firstNameField','private By continueButton','Paso 1, el formulario: cuatro locators CSS por id.'),
 ('private By itemTotal','private By finishButton','Paso 2, el resumen. <code>.summary_subtotal_label</code> es el "Item total", la suma antes de impuestos. El botón Finish está en XPath.'),
 ('private By successMessage',None,'Paso 3, el mensaje final, buscado con XPath por etiqueta y clase.'),
 ('public void fillInformation','driver.findElement(continueButton).click()','Escribe nombre, apellido y código postal y pulsa Continue.'),
 ('public double getItemTotal','Double.parseDouble','Lee "Item total: $39.98", quita el texto de delante y devuelve solo el número: 39.98.'),
 ('public void finish()','driver.findElement(finishButton)','Pulsa Finish para terminar el pedido.'),
 ('public String getSuccessMessage','return driver.findElement(successMessage)','Devuelve el título de la última página. Si todo fue bien, es "Thank you for your order!".'),
],'<b>Dilo así:</b> «CheckoutPage cubre el formulario, el resumen y el final. Lee el Item total como número para compararlo en la prueba.»'),
]),
('C','Pruebas',[
(T+'BaseTest.java','java','La clase madre de las pruebas. Abre un navegador nuevo antes de cada prueba y lo cierra después. Así cada prueba empieza limpia y ninguna depende de otra.',[
 ('protected WebDriver driver;',None,'El navegador. <b>protected</b>: las clases que heredan de BaseTest, como CheckoutTest, pueden usarlo.'),
 ('    @BeforeMethod','public void setUp','<b>@BeforeMethod</b>: corre antes de cada prueba. <b>@Parameters</b> recibe el navegador de testng.xml. <b>@Optional("chrome")</b>: si no llega ninguno, por ejemplo al lanzar desde el IDE, usa Chrome.'),
 ('if (browser.equals("firefox"))','driver = new ChromeDriver','Si piden firefox abre Firefox; si no, Chrome. Selenium Manager descarga solo el driver correcto.'),
 ('driver.manage().window().maximize()',None,'Ventana maximizada, para que todos los botones se vean.'),
 ('implicitlyWait',None,'<b>Espera implícita</b>: si un elemento aún no está en la página, Selenium lo sigue buscando hasta 10 segundos antes de fallar.'),
 ('driver.get(',None,'Abre la web de la tienda.'),
 ('    @AfterMethod','driver.quit()','<b>@AfterMethod</b>: corre después de cada prueba, también si falló, y cierra el navegador. El <code>if</code> evita un error si el navegador no llegó a abrirse.'),
 ('private ChromeOptions chromeOptions','return options','Apaga el gestor de contraseñas de Chrome. Sin esto, tras el login sale un aviso de "cambia tu contraseña" que tapa los botones y rompe la prueba.'),
],'Cada bloque &lt;test&gt; de testng.xml crea su propio objeto de prueba, así que Chrome y Firefox nunca comparten el mismo <code>driver</code>. Por eso aquí no hace falta ThreadLocal.<br><b>Dilo así:</b> «BaseTest abre el navegador que dice testng.xml antes de cada prueba y lo cierra al final.»'),
(T+'CheckoutTest.java','java','Las dos pruebas que pide la tarea, UC-1 y UC-2, con sus datos.',[
 ('public class CheckoutTest extends BaseTest',None,'<b>extends BaseTest</b>: hereda el navegador y la apertura y cierre automáticos.'),
 ('@DataProvider(name = "oneProduct")','};','Los datos de UC-1: un producto por fila. Hay 2 filas, así que UC-1 corre 2 veces. Para probar otro producto, se añade una fila.'),
 ('@DataProvider(name = "twoProducts")','};','Los datos de UC-2: dos productos por fila, también 2 filas.'),
 ('@Test(dataProvider = "oneProduct"','public void checkoutOneItem','<b>@Test</b> marca el método como prueba. <b>dataProvider</b> dice de dónde salen los datos y <b>description</b> es el nombre que se ve en Allure.'),
 ('new LoginPage(driver).login','Assert.assertEquals(productsPage.getTitle()','Entra en la web y comprueba que el título es "Products". Cada método devuelve la página siguiente, así el código se lee como el camino del usuario.'),
 ('productsPage.addToCart(product)','cartPage.getProductNames().contains(product)','Añade el producto, abre el carrito y comprueba que está. Si no, el mensaje dice qué producto falta.'),
 ('CheckoutPage checkoutPage = cartPage.checkout()','"Thank you for your order!"','Rellena el formulario, termina el pedido y comprueba el mensaje final.'),
 ('@Test(dataProvider = "twoProducts"','public void checkoutTwoItems','UC-2: recibe dos productos.'),
 ('double expectedTotal','productsPage.addToCart(secondProduct)','Lee los dos precios <b>en el catálogo, antes de comprar</b>, y los suma. Luego añade los dos productos.'),
 ('Assert.assertTrue(cartPage.getProductNames().contains(firstProduct)','contains(secondProduct)','Comprueba que los dos productos están en el carrito.'),
 ('Assert.assertEquals(checkoutPage.getItemTotal()',None,'La comprobación clave de UC-2: el Item total es igual a la suma. El <b>0.01</b> es la diferencia permitida, porque double no guarda algunos decimales exactos. Después termina igual que UC-1.'),
],'2 filas de UC-1 + 2 filas de UC-2 = 4 ejecuciones. Por 2 navegadores = <b>8 pruebas</b>.<br><b>Dilo así:</b> «CheckoutTest tiene UC-1 y UC-2. Los productos vienen de un DataProvider, y cada prueba comprueba el carrito y el mensaje final. UC-2 además compara el Item total con la suma de precios.»'),
]),
]
