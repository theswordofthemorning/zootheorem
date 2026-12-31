# Glosario

[Índice](README.md) · [English](en/GLOSSARY.md)

| Palabra | Qué significa |
|---|---|
| **T**, el atajo | n/2 si n es par, (3n+1)/2 si es impar. |
| **C**, el mapa clásico | n/2 si n es par, 3n+1 si es impar. Un paso impar de T son dos pasos de C. |
| **Encuentro** | Dos caminos que pisan el mismo número. Si es a la misma hora, se dice **fusión**. Si los relojes son distintos, basta para la igualdad identitaria. |
| **Fusión equilibrada** | Los dos caminos dieron el mismo número de pasos impares. Vale para toda la clase de restos. |
| **Paso mixto** | Uno de los dos viajeros está en un par y el otro en un impar. Si no, el paso es **compartido**. |
| **Estrato** | Las fusiones con un mismo número de pasos mixtos. |
| **Vórtice** | La pareja {b, 3b+1} con b impar: se juntan en el paso siguiente. |
| **Clase de restos** | Todos los números con el mismo resto módulo 2^k. |
| **Nivel**, generación | El exponente k. Bajar un nivel parte cada clase en dos. |
| **Padre** | Una de las 6800 familias r + 589824t que siguen pendientes. |
| **Subfamilia** | Una parte de un padre, con t fijo módulo 2^b·3^h. |
| **Palabra** | Una lista de ceros y unos que dice las paridades: 0 par, 1 impar. |
| **Cadena**, estado (k, c) | Una pareja escrita como {v, 3^k·v + c}. El número v es el **ancla** y k es la **altura en la torre**. |
| **Palabra viva** | La que aún no ha llevado a la fusión. |
| **Cadena modificada** | La misma cadena, pero en (1, 1) rebota a (2, 2) y nunca se detiene. |
| **a(k)** | Cuántas clases módulo 2^k se han juntado con su vecina en a lo sumo k pasos. |
| **b(t)** | Las clases que se estrenan: b(t) = a(t+1) − 2a(t). |
| **φ** | El límite de a(k)/2^k: la proporción de parejas de vecinos que se juntan. Las [Martas](fichas/martas.md) demuestran que vale 1. |
| **Altura de n** | Cuántos pasos de C tarda n en llegar a 1. No es la altura en la torre. |
| **Residuo** | Res(n) = 2^divisiones/(3^impares·n), hasta la primera llegada a 1. |
| **λ** | Dos usos distintos: un ritmo de crecimiento en Pumas, Langostas y Lobas, y la carga E − 2O en Pingüinas y Flamencas. |
| **v₂(x)** | Cuántas veces se puede dividir x por 2. |
| **Densidad** | La proporción de números hasta x, cuando x crece. Densidad 1 no significa «todos». |
| **Fantasmas** | Los ciclos negativos de T: los de −1, −5 y −17. |
| **Viajero** | Cualquier miembro de los 6800 padres. |
| **Casilla** | Una subfamilia pequeña, vista como un cuadro de un tablero: los t con un mismo resto módulo 2^b·3^h. |
| **Bits** y **trits** | Las b cifras binarias y las h cifras en base 3 que se fijan en una casilla. |
| **Plazo** | Un número de pasos en el que algo tiene que haber ocurrido. |
| **Visitante** | Un número, casi siempre menor, cuyo camino pasa por el mismo sitio. |
| **V**, uve | Dos caminos que se encuentran, y el punto donde lo hacen. |
| **Enlace** de D pasos | Dos viajeros que se tocan dando cada uno a lo más D pasos. |
| **Red de 45** | Los viajeros unidos por enlaces de 45 pasos. Recupera toda la igualdad identitaria entre ellos. |
| **Red de 14 y 28** | Otra red, con piezas de 14 y 28 pasos. En el laboratorio se llama red de Omar. |
| **Desfase** | La diferencia de pasos y la diferencia de impares de dos caminos que se encuentran. |
| **Cruce** | Un salto de 28 pasos que lleva a un viajero menor sin que el camino haya bajado todavía. |
| **Muro** | El sitio donde se detiene un método, con un número que lo enseña y una prueba. |
| **Preprint** | Un artículo publicado sin revisión por pares. Todos los del laboratorio lo son. |
