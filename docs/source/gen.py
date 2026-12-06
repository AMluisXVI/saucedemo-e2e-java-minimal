import html,re,sys,json,os,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from files import FILES
D=os.path.dirname(os.path.abspath(__file__)); e=html.escape
PAGES=json.load(open(D+'/pages.json')) if os.path.exists(D+'/pages.json') else {}
KW=r'\b(package|import|public|private|protected|static|final|class|enum|abstract|extends|implements|return|new|if|else|try|catch|finally|throw|switch|case|default|void|boolean|int|byte|super|this|null|true|false)\b'
PAT={'java':r'(?P<c>//.*|/\*\*.*|^\s*\*.*)|(?P<s>"(?:[^"\\]|\\.)*")|(?P<a>@\w+)|(?P<k>'+KW[0:]+')',
'xml':r'(?P<c><!--.*?(?:-->|$)|^\s+even if an outdated.*)|(?P<s>"[^"]*")|(?P<k></?[\w:.!?-]+|/?>)',
'json':r'(?P<k>"[^"]*"(?=\s*:))|(?P<s>"(?:[^"\\]|\\.)*")','properties':r'(?P<c>^#.*)|(?P<k>^[\w.]+(?==))',
'gherkin':r'(?P<a>@[\w-]+)|(?P<s>"[^"]*")|(?P<k>^\s*(?:Feature|Background|Scenario Outline|Examples):|^\s*(?:Given|When|Then|And)\b)','txt':r'(?P<k>$^)'}
def hl(line,lang):
    out='';pos=0
    for m in re.finditer(PAT[lang],line):
        if m.end()==m.start(): continue
        out+=e(line[pos:m.start()])+f'<i class="{m.lastgroup if m.lastgroup in "csak" else "k"}">{e(m.group())}</i>'; pos=m.end()
    return out+e(line[pos:])
def code(path,lang):
    L=open(path).read().rstrip('\n').split('\n')
    return f'<div class="code{" short" if len(L)<32 else ""}">'+''.join(f'<div class="l"><span class="n">{i}</span><span class="t">{hl(x,lang) or " "}</span></div>' for i,x in enumerate(L,1))+'</div>'
def rng(path,a,b):
    L=open(path).read().split('\n')
    def find(text,start):
        for k in range(start,len(L)):
            if text in L[k]: return k
        sys.exit(f'{path}: text not found: {text!r}. Update it in docs/source/files.py')
    i=find(a,0); j=find(b,i) if b else i
    return f'{i+1}' if i==j else f'{i+1}–{j+1}'
def table(head,rows,cls='',w=None):
    cg='<colgroup>'+''.join(f'<col style="width:{x}%">' for x in w)+'</colgroup>' if w else ''
    return f'<table class="{cls or ("keep" if len(rows)<14 else "")}">{cg}<thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
# Every file of the project must be explained, or the counts in the text would be wrong.
missing={os.path.join(r,f) for r,_,fs in os.walk('src') for f in fs}-{p for _,_,fs in FILES for p,*_ in fs}
if missing: sys.exit(f'Not documented in docs/source/files.py: {sorted(missing)}')
MES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
HOY=datetime.date.today()
TOC=[]
def h1(n,t): TOC.append((1,f's{n}',f'{n}. {t}')); return f'<h1 id="s{n}" class="{"flow" if n in (3,12) else ""}"><span>{n}</span>{t}</h1>'
def h2(i,t,toc=True):
    if toc: TOC.append((2,i,t))
    return f'<h2 id="{i}">{t}</h2>'
c=lambda s:f'<code>{e(s)}</code>'
B=[]
B+= [h1(1,'Qué es este proyecto'),
'<p>Es un proyecto de <b>pruebas automáticas</b>, en su versión <b>mínima</b>. Un programa abre la tienda de práctica <b>saucedemo.com</b> en un navegador de verdad y hace lo mismo que un comprador: entra con su usuario, añade productos, mira el carrito, escribe sus datos y termina el pedido. Por el camino comprueba que cada paso sale bien.</p>',
'<p>Hace lo mismo que la versión completa, pero con <b>lo justo</b>: 6 clases Java, 3 librerías y sin Cucumber, sin log y sin capas extra. Es como lo escribiría alguien que empieza con la automatización. Las mismas pruebas corren <b>en Chrome y en Firefox al mismo tiempo</b>, y al terminar queda un informe visual (Allure).</p>',
'<p class="note"><b>En una frase:</b> «Es un robot que compra en saucedemo.com en dos navegadores a la vez y avisa si algo no sale como debería, con el mínimo código posible.»</p>',
'<div class="kpis"><div><b>2</b>casos de uso</div><div><b>4</b>filas de datos</div><div><b>2</b>navegadores</div><div><b>8</b>ejecuciones</div><div><b>8 de 8</b>en verde</div></div>',
'<p class="sm">Ejecución documentada: 4 de diciembre de 2026, con ventanas, 8 tests, 0 fallos, 22 segundos según Allure. Las capturas son de esa ejecución.</p>',
h2('req','Lo que pedía la tarea y dónde está'),
table(['Lo que se pedía','Cómo se hizo','Dónde mirar'],[
['UC-1: comprar un producto','Una prueba que recibe el producto como dato; se prueba con 2 productos','CheckoutTest.java'],
['UC-2: comprar varios productos','La misma idea con dos productos y la suma de precios; se prueba con 2 parejas','CheckoutTest.java'],
['Usar Selenium WebDriver','Selenium 4.53.0','pom.xml, BaseTest.java'],
['Chrome y Firefox a la vez','Dos bloques en testng.xml con parallel="tests"','testng.xml'],
['Page Object Model','Una clase por pantalla (4)','pages/'],
['Locators CSS y XPath','12 CSS y 4 XPath','pages/'],
['Informe Allure','allure-testng guarda los resultados; el plugin crea el informe','pom.xml'],
['README con instrucciones','Cómo ejecutar y ver el informe','README.md'],
],w=[28,44,28]),
h1(2,'Ideas básicas antes de empezar'),
'<p>Si es la primera vez que ves un proyecto así, lee esta parte primero. Cada idea va con un ejemplo.</p>']
IDEAS=[('Prueba automática','Un programa que usa la web por ti y revisa que todo salga bien. Es como un robot que repite la misma compra sin cansarse.','Ejemplo: en vez de comprar a mano una mochila cada día, lanzas un comando y el robot lo hace en segundos.'),
('Prueba E2E (de extremo a extremo)','Se prueba el recorrido completo, del principio al final, como lo haría una persona.','Ejemplo: desde escribir el usuario hasta ver "Thank you for your order!".'),
('Selenium WebDriver','La librería que mueve el navegador desde Java. Es el mando a distancia del navegador.','Ejemplo: <code>driver.get(url)</code> abre una página; <code>click()</code> hace clic.'),
('Driver del navegador','Un programa pequeño que traduce las órdenes de Selenium a cada navegador: chromedriver para Chrome y geckodriver para Firefox.','No hay que instalarlos: Selenium Manager descarga el correcto.'),
('Locator','La "dirección" de un elemento en la página, para que Selenium lo encuentre. Se escribe en CSS o en XPath.','Ejemplo: <code>#user-name</code> significa "el elemento con id user-name".'),
('CSS o XPath','CSS es corto y fácil de leer. XPath es más largo, pero puede buscar por el texto que se ve, y CSS no.','Ejemplo: solo XPath puede decir "la tarjeta que contiene el texto Sauce Labs Backpack".'),
('Espera implícita','La web tarda un poco en mostrar las cosas. Con una espera implícita, Selenium sigue buscando un elemento hasta 10 segundos antes de rendirse. Se pone una vez y vale para todo.','Es como decir: "si no lo ves, vuelve a mirar durante 10 segundos".'),
('Assert (comprobación)','Una línea que compara lo que hay con lo que debería haber. Si no coinciden, la prueba falla y explica por qué.','Ejemplo: «expected [Products] but found [...]».'),
('Page Object Model (POM)','Una clase Java por cada pantalla de la web. Cada clase sabe dónde están sus botones y qué se puede hacer en ella.','Es como un manual por cada habitación: si cambia un botón, se corrige en un solo manual.'),
('Anotación','Una marca con @ encima de un método, que le dice a TestNG cuándo usarlo.','Ejemplo: <code>@Test</code> es una prueba; <code>@BeforeMethod</code> corre antes de cada prueba.'),
('DataProvider','Un método que devuelve una tabla de datos. La prueba se repite una vez por cada fila.','Ejemplo: dos filas con dos productos distintos dan dos ejecuciones de UC-1.'),
('Hilo y paralelo','Un hilo es una tarea que corre al mismo tiempo que otra. Aquí hay dos: uno usa Chrome y el otro Firefox.','Es como dos cajeros atendiendo a la vez, cada uno con su cliente.'),
('Maven','La herramienta que descarga las librerías y lanza las pruebas con un comando. El pom.xml es su lista de la compra.','Ejemplo: <code>mvn clean test</code>.'),
('TestNG','El motor que ejecuta las pruebas, las cuenta y las corre en paralelo. Trae también los asserts.','Su archivo de ajustes es testng.xml.'),
('Allure','Crea un informe web con cada prueba, sus datos, cuánto tardó y el error si falló.','Se abre con <code>mvn allure:serve</code>.')]
B+=['<div class="qa"><p class="q">'+t+'</p><p>'+d+'</p><p class="ej">'+x+'</p></div>' for t,d,x in IDEAS]
B+=['<p class="note"><b>Cómo encaja todo:</b> Maven arranca TestNG. TestNG lee testng.xml y abre dos hilos, uno con Chrome y otro con Firefox. En cada hilo, BaseTest abre el navegador, CheckoutTest hace la compra usando las páginas, y las páginas usan Selenium. Al final, Allure guarda el resultado de cada prueba.</p>',
h1(3,'Herramientas usadas'),
table(['Herramienta','Versión','Qué hace, en simple'],[
['Java','17 (compila)','El lenguaje del proyecto. Se probó ejecutando con Java 25.'],
['Maven','3.9','Descarga las librerías y lanza todo con <code>mvn clean test</code>.'],
['Selenium WebDriver','4.53.0','Mueve el navegador. Lo pide la tarea.'],
['TestNG','7.12.0','Ejecuta las pruebas, las corre en los dos navegadores a la vez y da los asserts.'],
['Allure','2.35.6','Guarda los resultados y crea el informe.'],
],w=[22,15,63]),
h1(4,'Cómo está organizado'),
'<p>Solo hay <b>dos carpetas de código</b> y cada una hace un trabajo. Piensa en un restaurante pequeño:</p>',
'<div class="layers"><div><b>1. Pruebas</b><span>El cliente que pide y prueba el plato: qué se compra y qué se comprueba (CheckoutTest)</span></div><div><b>2. BaseTest</b><span>Quien abre y cierra el local: abre el navegador antes de cada prueba y lo cierra después</span></div><div><b>3. Page Objects</b><span>Los cocineros: cada uno conoce su pantalla y sus botones (LoginPage, ProductsPage, CartPage, CheckoutPage)</span></div><div><b>4. Selenium</b><span>Las manos que hacen el trabajo en Chrome y Firefox</span></div></div>',
'<p>La ventaja: si la web cambia un botón, solo se corrige una página. Las pruebas no se tocan.</p>',
h2('flow','Qué pasa al escribir mvn clean test'),
'<ol><li>Maven borra la carpeta <code>target/</code>, descarga lo que falte y compila.</li><li>Surefire lee <code>testng.xml</code> y abre dos hilos: uno con browser=chrome y otro con browser=firefox.</li><li>Cada hilo crea su propio objeto CheckoutTest, con su propio <code>driver</code>.</li><li>Antes de cada prueba, <code>setUp</code> abre un navegador limpio en saucedemo.com.</li><li>La prueba corre una vez por cada fila de su DataProvider: 2 de UC-1 y 2 de UC-2.</li><li>Después de cada prueba, <code>tearDown</code> cierra el navegador, aunque haya fallado.</li><li>allure-testng guarda los resultados en <code>target/allure-results</code>. El informe se abre aparte con <code>mvn allure:serve</code>.</li></ol>',
h2('pat','Ideas de diseño que usa'),
'<p class="pu">No hay patrones avanzados a propósito. Estas son las tres ideas que sí usa:</p>',
table(['Idea','Dónde','Qué problema resuelve'],[
['Page Object Model','pages/','Que los botones de una pantalla estén en un solo sitio. Si cambian, se corrige una clase.'],
['Clase base (herencia)','BaseTest','No repetir en cada prueba el código que abre y cierra el navegador.'],
['Pruebas guiadas por datos','@DataProvider en CheckoutTest','Probar otro producto añadiendo una fila, sin escribir otra prueba.'],
],w=[24,26,50]),
h1(5,'Mapa de archivos'),
'<pre class="tree">'+e('''Final Task Java Junior
├── pom.xml                      librerías y plugins
├── testng.xml                   Chrome y Firefox a la vez
├── README.md                    instrucciones de uso
├── .gitignore                   lo que Git no guarda
├── docs/                        este documento y su fuente
└── src/test
    ├── java
    │   ├── pages                una clase por pantalla
    │   │   ├── LoginPage.java
    │   │   ├── ProductsPage.java
    │   │   ├── CartPage.java
    │   │   └── CheckoutPage.java
    │   └── tests
    │       ├── BaseTest.java       abre y cierra el navegador
    │       └── CheckoutTest.java   UC-1 y UC-2
    └── resources/allure.properties carpeta de resultados''')+'</pre>',
'<p>Son <b>11 archivos</b>: 6 clases Java, 1 recurso y 4 en la raíz. La carpeta <code>docs/</code> guarda este PDF y el script que lo genera. Al ejecutar, Maven crea además <code>target/</code> (clases y resultados), que no se edita ni se entrega.</p>',
h1(6,'Archivo por archivo'),
'<p>Cada apartado muestra el archivo completo, copiado del proyecto, y debajo una tabla que explica sus líneas. Las líneas sin explicación son imports, llaves, comentarios o código que se entiende solo. Los comentarios del código (en inglés, tras // o entre /** */) explican en una línea qué hace cada parte. Muchos archivos terminan con un <b>Dilo así</b>: una frase corta para explicarlo en voz alta.</p>']
k=0
for let,title,fs in FILES:
    B.append(h2('g'+let,f'{let}. {title}'))
    for p,l,pu,ex,no in fs:
        k+=1; name=p.split('/')[-1]; iid=f'f{k}'; TOC.append((3,iid,name))
        B.append(f'<section class="file"><h3 id="{iid}">{name}</h3><p class="path">{p}</p><p class="pu">{pu}</p>{code(p,l)}'+table(['Líneas','Qué hace'],[[rng(p,a,b),t] for a,b,t in ex],'ex keep' if len(ex)<7 else 'ex',[11,89])+(f'<p class="note">{no}</p>' if no else '')+'</section>')
TOC.append((3,'freadme','README.md'))
B.append('<section class="file"><h3 id="freadme">README.md</h3><p class="path">README.md</p><p class="pu">Las instrucciones de uso que pide la tarea. Está en inglés, como la tarea. Tiene estas partes:</p>'+table(['Parte','Qué cuenta'],[['What is tested','Qué hacen UC-1 y UC-2 y cuántas pruebas salen'],['Requirements','Qué hay que tener instalado: JDK 17, Maven 3.9, Chrome y Firefox'],['Run the tests','El comando <code>mvn clean test</code>'],['Allure report','Cómo crear y abrir el informe'],['Project structure','El árbol de carpetas y ejemplos de locators']],w=[28,72])+'</section>')
B+=[h1(7,'Todos los locators'),
'<p>Hay 16 locators: <b>12 CSS y 4 XPath</b>. Usan el <b>id</b> (con #) o la <b>clase</b> (con punto) que ya tiene cada elemento de la web.</p>',
'<p>Dos XPath son imprescindibles: las plantillas de ProductsPage, que buscan la tarjeta de un producto <b>por su nombre visible</b>. Los otros dos (Finish y el mensaje final) también podrían ser CSS; están en XPath para mostrar los dos tipos, como pide la tarea.</p>']
loc=[]
for f in ['LoginPage','ProductsPage','CartPage','CheckoutPage']:
    s=open(f'src/test/java/pages/{f}.java').read()
    for m in re.finditer(r'private (?:By (\w+) = By\.(cssSelector|xpath)\("(.*)"\)|String (\w+Xpath) = "(.*)");',s):
        loc.append([f,m[1] or m[4],'CSS' if m[2]=='cssSelector' else 'XPath',c(m[3] or m[5])])
assert len(loc)==16 and sum(x[2]=='CSS' for x in loc)==12,len(loc)
B+=[table(['Página','Nombre','Tipo','Locator'],loc,'loc',[18,20,8,54]),
'<p class="note"><b>Algo a mejorar:</b> las clases como <code>.title</code> sirven para el diseño y pueden cambiar si alguien cambia los estilos. La versión completa usa el atributo <code>data-test</code>, que la web pone a propósito para las pruebas y es más estable.</p>',
h1(8,'Todas las comprobaciones'),
'<p>Hay <b>4 tipos de comprobación</b> en CheckoutTest. Cada prueba de UC-1 hace 3 y cada una de UC-2 hace 5, porque mira los dos productos del carrito y la suma.</p>',
table(['Qué se comprueba','Assert','UC-1','UC-2'],[['Tras el login se ve "Products"','assertEquals','1','1'],['El producto está en el carrito','assertTrue con mensaje','1','2'],['Item total = suma de precios','assertEquals con margen 0.01 y mensaje','0','1'],['Sale "Thank you for your order!"','assertEquals','1','1']],w=[38,38,12,12]),
'<p class="note"><b>Sobre "el precio final es igual a la suma".</b> La página muestra tres importes: Item total (suma de productos), Tax (impuesto) y Total. El <b>Total</b> lleva impuesto, así que nunca es igual a la suma. Por eso se compara el <b>Item total</b>. Los precios son <b>double</b>, y double no guarda algunos decimales exactos: 7.99 + 49.99 da 57.980000000000004. Por eso el assert permite una diferencia de 0.01.</p>',
h2('err','Qué pasa cuando algo sale mal'),
table(['Si pasa esto…','…el proyecto hace esto'],[['Un elemento no aparece','Lo sigue buscando 10 s (espera implícita) y luego falla con NoSuchElementException, que dice qué locator buscaba'],['Una comprobación no se cumple','Falla con "expected [...] but found [...]" y, si lo tiene, el mensaje del assert'],['Falla una prueba','tearDown cierra el navegador igual, y las demás pruebas siguen'],['No llega el parámetro browser','@Optional usa Chrome']],w=[36,64]),
h1(9,'Cómo ejecutar y ver el informe'),
table(['Comando','Qué hace'],[[c('mvn clean test'),'Las 8 pruebas, en los dos navegadores a la vez'],[c('mvn allure:serve'),'Crea el informe y lo abre en el navegador'],[c('mvn allure:report'),'Crea el informe en target/site/allure-maven-plugin']],w=[40,60]),
'<p class="sm">Usa siempre <code>clean</code>: sin él, los resultados de ejecuciones anteriores se suman al informe.</p>',
'<figure><img src="img/overview.png"><figcaption>Resumen de Allure: 8 tests, 100 % en verde.</figcaption></figure>',
'<figure><img src="img/test.png"><figcaption>UC-2 en Chrome: los productos usados (arg0, arg1) y el navegador como parámetro.</figcaption></figure>',
'<p>Una prueba que nunca falla no demuestra nada. Por eso se hizo una copia del proyecto con dos errores a propósito: un mensaje final esperado incorrecto y un precio esperado con 1 dólar de más. Las 8 pruebas fallaron con mensajes claros. El proyecto real no se tocó.</p>',
'<figure><img src="img/failed.png"><figcaption>Fallo provocado en UC-2: esperaba 40.98 y encontró 39.98, con el mensaje del assert delante.</figcaption></figure>',
'<p>allure-testng pone el parámetro <b>browser</b> de testng.xml en cada prueba. Por eso Allure distingue Chrome de Firefox y muestra 8 pruebas, no 4, sin código extra.</p>',
h1(10,'Comparación con la versión completa'),
table(['Tema','Versión mínima','Versión completa'],[
['Clases Java','6','15'],
['Librerías','3: Selenium, TestNG, Allure','Además Cucumber y Log4j2'],
['Cómo se escriben las pruebas','Métodos @Test en Java','Frases Given/When/Then (BDD con Cucumber)'],
['Datos de prueba','@DataProvider','Tabla Examples en el .feature'],
['Navegador por hilo','Un objeto de prueba por bloque de testng.xml','ThreadLocal en DriverManager'],
['Cómo se crea el navegador','if / else en BaseTest','Simple Factory (DriverFactory)'],
['Esperas','Implícita, 10 s','Explícitas en BasePage'],
['Locators','id y clase CSS','Atributo data-test'],
['Precios','double con margen 0.01','BigDecimal, exacto'],
['Ajustes','Escritos en el código','config.properties, se cambian con -D'],
['Log','No hay','Log4j2 con el navegador en cada línea'],
['Capturas al fallar','No hay','Sí, en Allure'],
['Modo sin ventanas','No hay','-Dheadless=true'],
],w=[26,37,37]),
'<p><b>Cuándo usar cada una:</b> la mínima sirve para aprender y para explicar la idea en pocos minutos. La completa es la que pide la tarea para la nota máxima: BDD cuenta 10 puntos y el log 4 de bonus, y la mínima no los tiene.</p>',
h1(11,'Preguntas que te pueden hacer')]
QA=[('¿Qué hace tu proyecto, en pocas palabras?','Prueba la compra completa en saucedemo.com, con uno y con dos productos, en Chrome y Firefox a la vez. Al final deja un informe en Allure.'),
('¿Cómo corren los dos navegadores a la vez?','testng.xml tiene dos bloques <test>, uno con browser=chrome y otro con browser=firefox, y parallel="tests" corre cada bloque en su hilo.'),
('¿Cómo evitas que los navegadores se mezclen?','TestNG crea un objeto CheckoutTest para cada bloque <test>. Cada objeto tiene su propio campo driver, así que Chrome y Firefox nunca lo comparten.'),
('¿Por qué espera implícita y no Thread.sleep?','Thread.sleep espera siempre el tiempo completo. La espera implícita sigue en cuanto encuentra el elemento, y solo espera los 10 s si no aparece.'),
('¿Por qué el 0.01 en el assert del total?','Porque double no guarda bien algunos decimales: 7.99 + 49.99 da 57.980000000000004. Con un margen de 0.01, 57.98 y 57.980000000000004 cuentan como iguales.'),
('¿Por qué los asserts no están en las páginas?','La página solo dice lo que hay en pantalla. Quien decide si está bien es la prueba. Así la misma página sirve para otras pruebas.'),
('¿Cuándo usas XPath y cuándo CSS?','CSS por defecto, porque es más corto. XPath cuando hay que buscar por el texto visible, como la tarjeta de un producto por su nombre.'),
('¿Qué pasa si cambia un botón en la web?','Cambio el locator en una sola página. Las pruebas no se tocan.'),
('¿Cómo probarías otro producto?','Añado una fila en el DataProvider. No hace falta escribir otra prueba.'),
('¿Por qué los precios se leen en el catálogo y no en el carrito?','Porque así se comprueba de verdad: si la web sumara mal o cambiara un precio al pasar al carrito, la prueba lo detectaría.'),
('¿Para qué sirve el aviso de Chrome que apagas?','Chrome avisa de contraseñas filtradas tras el login y ese aviso tapa los botones. Se apaga con las preferencias de ChromeOptions.'),
('¿Qué le añadirías primero?','Esperas explícitas, locators con data-test y BigDecimal para los precios. Son los cambios que hacen la versión completa más estable.')]
B+=['<div class="qa"><p class="q">'+e(q)+'</p><p>'+e(a)+'</p></div>' for q,a in QA]
B+=[h1(12,'Lo que no se probó'),
'<ul><li>Solo se probó en Linux (Fedora), con Chrome y Firefox recientes. No se probó en Windows ni en macOS.</li><li>Se ejecutó con Maven y Java 25. El código está compilado para Java 17, pero no se probó con un Java 17 real.</li><li>No se probó sin ventanas (headless): esta versión no tiene esa opción.</li><li>Las pruebas necesitan internet y que saucedemo.com funcione.</li><li>La espera implícita no espera a que un botón se pueda pulsar, solo a que exista. En esta web basta, pero en webs más lentas podría fallar algún clic.</li></ul>']
toc=''.join(f'<a class="t{l}" href="#{i}"><span>{t}</span><b>{PAGES.get(i,"")}</b></a>' for l,i,t in TOC)
CSS='''@page{size:A4;margin:18mm 17mm 18mm;@bottom-right{content:counter(page);font:8.5pt "Open Sans";color:#5b6770}@bottom-left{content:"SauceDemo E2E mínimo · Documentación";font:8.5pt "Open Sans";color:#5b6770}}
@page:first{margin:0;@bottom-right{content:none}@bottom-left{content:none}}
*{box-sizing:border-box}body{margin:0;font:10pt/1.5 "Open Sans",sans-serif;color:#1c2a33;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.cover{height:297mm;width:210mm;background:#10302f;color:#f3f7f4;padding:60mm 24mm 24mm;display:flex;flex-direction:column;break-after:page}
.cover h1{all:unset;font:700 38pt/1.12 "Red Hat Display";max-width:150mm}.cover p{font-size:13pt;color:#b9d3cc;max-width:135mm;margin:8mm 0 0}.cover .f{margin-top:auto;font-size:10pt;color:#b9d3cc}.cover .bar{width:34mm;height:2.2mm;background:#3ddc91;margin-bottom:10mm}
.toc{break-after:page}.toc h1{break-before:auto}.toc a{display:flex;justify-content:space-between;color:inherit;text-decoration:none;border-bottom:.2mm dotted #c3cdd0}.toc{line-height:1.27}.toc .t1{font-weight:600;margin-top:1.1mm}.toc .t2{padding-left:6mm;font-size:9.4pt}.toc .t3{padding-left:13mm;font-size:8.6pt;color:#45545d;line-height:1.34}.toc b{font-weight:600}
h1{font:700 20pt/1.2 "Red Hat Display";color:#10302f;break-before:page;margin:0 0 5mm;padding-bottom:2.5mm;border-bottom:.7mm solid #1f9d6b}h1 span{color:#17784f;margin-right:4mm}
h2{font:700 14pt/1.25 "Red Hat Display";color:#10302f;margin:8mm 0 3mm;break-after:avoid}h3{font:700 12.5pt/1.2 "Red Hat Display";color:#17784f;margin:0;break-after:avoid}
p{margin:0 0 2.8mm;orphans:3;widows:3}.sm{font-size:9pt;color:#45545d}.path{font:8.4pt "Liberation Mono";color:#5b6770;margin:.6mm 0 2mm;break-after:avoid}
li{margin-bottom:1.3mm}code{font:8.7pt "Liberation Mono";background:#eaf1ee;padding:0 1mm;border-radius:.6mm;overflow-wrap:anywhere}
table{width:100%;border-collapse:collapse;margin:1mm 0 4mm;font-size:9pt;table-layout:fixed}th{background:#10302f;color:#f3f7f4;text-align:left;padding:1.6mm 2.2mm;font-weight:600}td{padding:1.5mm 2.2mm;border-bottom:.2mm solid #d3dcdd;vertical-align:top;overflow-wrap:anywhere}tr{break-inside:avoid}thead{display:table-header-group}
.ex td:first-child{font:8.4pt "Liberation Mono";color:#17784f;white-space:nowrap}.loc{font-size:7.9pt}.loc td{padding:1.1mm 2mm}.loc code{font-size:7.2pt}
.keep,.short{break-inside:avoid}.pu{break-after:avoid}.code .l:nth-child(-n+6){break-after:avoid}h1.flow{break-before:auto;break-after:avoid;margin-top:11mm}.file{margin:7mm 0 9mm}.code{border:.2mm solid #d3dcdd;background:#f6f9f8;border-radius:1mm;padding:1.5mm 0;margin:2mm 0 3mm;font:7.5pt/1.42 "Liberation Mono",monospace;-webkit-box-decoration-break:clone}
.l{display:flex;break-inside:avoid}.n{width:9mm;flex:none;text-align:right;padding-right:2.4mm;color:#8a979d}.t{white-space:pre-wrap;overflow-wrap:anywhere;flex:1;padding-right:2mm}
.code i{font-style:normal}.c{color:#6b7a80}.s{color:#9a4b12}.k{color:#13569b}.a{color:#7a3e9d}
.note{background:#fff6df;border:.2mm solid #ecd9a0;padding:2mm 3mm;font-size:9pt;border-radius:1mm;break-inside:avoid}
.kpis{display:flex;gap:3mm;margin:4mm 0}.kpis div{flex:1;background:#eaf1ee;padding:3mm;text-align:center;font-size:8.8pt;border-radius:1mm}.kpis b{display:block;font:700 17pt "Red Hat Display";color:#17784f}
.layers{margin:3mm 0}.layers div{display:flex;gap:4mm;background:#eaf1ee;border:.2mm solid #bcd3ca;padding:2.6mm 4mm;margin-bottom:1.4mm}.layers b{width:34mm;color:#10302f}
.tree{font:8.2pt/1.5 "Liberation Mono";background:#f6f9f8;border:.2mm solid #d3dcdd;padding:3mm 4mm;margin:0 0 4mm}
figure{margin:3mm 0 5mm;break-inside:avoid}figure img{display:block;margin:0 auto;width:80%;border:.2mm solid #c3cdd0}figcaption{text-align:center;font-size:8.8pt;color:#45545d;margin-top:1mm}
.qa{break-inside:avoid;margin-bottom:3.6mm}.qa p{margin:0}.q{font-weight:700;color:#10302f}.ej{color:#45545d;font-style:italic;font-size:9pt}'''
doc=f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>SauceDemo E2E mínimo: documentación</title><style>{CSS}</style></head><body><div class="cover"><div class="bar"></div><h1>SauceDemo E2E Versión mínima</h1><p>Explicación sencilla de cada archivo de la versión mínima: Java, Selenium, TestNG y Allure, con lo justo para cumplir la tarea.</p><div class="f">Final Task · Automated Testing with Java · EPAM<br>Describe el código del {HOY.day} de {MES[HOY.month-1]} de {HOY.year}</div></div><div class="toc"><h1 style="break-before:auto">Índice</h1>{toc}</div>{"".join(B)}</body></html>'
open(D+'/doc.html','w').write(doc); json.dump(TOC,open(D+'/toc.json','w'))
