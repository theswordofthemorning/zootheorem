# 🤖 Guía para una IA

[Índice](README.md) · [English](en/AI_GUIDE.md)

Has entrado en un zoológico de 78 ideas sobre la conjetura de Collatz. Cada animal es un resultado, una
medición o un error de un laboratorio que trabajó de julio a diciembre de 2026. **La conjetura sigue
abierta y nada de aquí la demuestra.**

## Qué leer

| Si necesitas | Abre |
|---|---|
| Entender la idea en poco texto | [recorrido de diez minutos](recorridos/diez-minutos.md) |
| Un animal concreto | `fichas/<id>.md`, con el id sin tildes: `raton`, `vicunas`, `aranas` |
| Todas las fichas a la vez | [`animales.json`](animales.json). En inglés, [`textos/en/animales.json`](textos/en/animales.json) |
| Un artículo contado en sencillo | [la biblioteca](pabellones/biblioteca.md) |
| Una secuencia de la OEIS | [las ocho secuencias](pabellones/secuencias.md) |
| Dónde falla cada método | [los ocho muros](pabellones/muros.md) |
| Cuándo pasó algo | [el calendario](pabellones/historia.md) |
| De qué idea viene cada idea | [las cinco fases](pabellones/fases.md) |
| El enunciado exacto de un teorema | [el gabinete de Lean](pabellones/lean.md) |
| Quién lo hizo antes, o a quién citar | [los visitantes ilustres](pabellones/visitantes.md) |
| Un número que se repite, como 1,585 | [el gabinete de las constantes](pabellones/constantes.md) |
| Cómo se trabajó y qué errores hubo | [el taller del método](pabellones/metodo.md) |
| Una técnica para otro problema | [la caja de herramientas](pabellones/herramientas.md) |
| Si una idea ya se probó y se dejó | [los senderos](pabellones/senderos.md) |
| Una afirmación o una corrección concreta | [el archivo](pabellones/archivo.md) y [`archivo.jsonl`](archivo.jsonl), una línea por afirmación |
| Qué sigue sin saberse | [la sala de las puertas](pabellones/abiertas.md) |
| Qué aportó Omar | [las sesenta ideas](pabellones/ideas.md) |
| Los pabellones a la vez | [`pabellones.json`](pabellones.json) y [`alas.json`](alas.json). En inglés, [`textos/en/pabellones.json`](textos/en/pabellones.json) y [`textos/en/alas.json`](textos/en/alas.json) |
| La relación con el registro del laboratorio | [`censo.json`](censo.json) |
| Una palabra rara | [glosario](GLOSARIO.md) |
| Los artículos y sus DOI | [portada del repositorio](../README.md#published-work) |

No hace falta cargarlo todo, y `visita.html` repite lo que ya está en los demás archivos. Hay tres programas para ir al grano:

```text
python3 zoo/busca.py --json residuo gao    # en qué sección está algo, una línea JSON por resultado
python3 zoo/numero.py 27                   # todo lo que el zoo sabe de un entero, calculado en el momento
python3 zoo/archivo.py --json fantasma     # las afirmaciones del laboratorio que lo mencionan
```

Y con esto filtras las fichas por su sello:

```python
import json
zoo = json.load(open("zoo/animales.json", encoding="utf-8"))["animales"]
for a in zoo:
    if any(sello == "refutado" for sello, _ in a["sellos"]):
        print(a["id"], "·", a["lema"])
```

## Los campos

Los nombres de los campos están en español en los dos idiomas.

| Campo | Qué trae |
|---|---|
| `dice`, `exacto` | La idea en palabras simples, y el enunciado con su mapa y sus hipótesis. |
| `sellos` | Pares `[sello, qué parte cubre]`. Es lo más importante de la ficha. En el archivo inglés sólo van los textos, en el mismo orden. |
| `limite` | Lo que el resultado **no** dice. |
| `arbol` | Su lugar: en el árbol de los 6800 padres o en el de las parejas de vecinos. |
| `historia` | Correcciones, nombres antiguos y procedencia, cuando la hay. |
| `doi` | El número final del DOI: `25173189` es `10.5281/zenodo.25173189`. |
| `sala`, `patio`, `vecinas` | Dónde vive y con quién se relaciona. |
| `en`, `nombre_en` | Resumen y nombre en inglés. |

El ejemplo numérico no está en el JSON: lo calcula `ejemplos.py` y aparece en la ficha. En `censo.json`,
cada animal tiene los números de sus afirmaciones, agrupados por estado, y las rutas de sus fuentes en la
versión `1cdde78` del laboratorio.

`pabellones.json` tiene seis listas: `articulos` (24), `secuencias` (8), `muros` (8), `pisos` (3), `historia` (por
meses) e `ideas` (60). Casi todas las entradas traen `limite` y `animales`, con el mismo sentido que en las fichas. Sus
ejemplos los calcula `vitrinas.py`.

`alas.json` tiene los otros pabellones:

| Lista | Qué trae |
|---|---|
| `fases`, `rutas` | Las 5 fases y sus 51 paradas. En `de` van las flechas: `[parada, tipo]`. El tipo `lectura` es un parecido, no una dependencia. |
| `teoremas` | 24 resultados con su `enunciado` literal de Lean, su archivo y lo que dicen en palabras. |
| `temas`, `visitantes` | 46 trabajos de otros, por tema, con los papers del laboratorio que los citan. |
| `constantes` | 12 números, qué miden y la trampa de cada uno en `aviso`. |
| `metodo`, `correcciones` | Cómo se trabajó, y 12 errores con lo que se creía y por qué era falso. |
| `abiertas` | 14 preguntas abiertas y el paper que plantea cada una. |
| `herramientas`, `programas` | 7 técnicas que sirven fuera de Collatz, y 17 programas del laboratorio. |
| `senderos` | 10 caminos laterales. `final` dice cómo acabó cada uno. |
| `ramas` | Las 9 ramas del archivo. |
| `tipos`, `tropiezos` | Las otras 75 correcciones, por grupos. `num` es su número en el registro. |

`archivo.jsonl` guarda el texto original de cada afirmación, sin corregir. Trae `id`, `estado`, `alcance`, `rama`, `animal`,
`pieza`, `texto` y `archivo`. Si una ficha y una línea del archivo no
dicen lo mismo, mira la fuente que enlazan las dos.

## Cómo citar un resultado

1. Di el **sello** de la parte que citas. Una ficha puede tener una parte demostrada y otra medida.
2. Di el **mapa**: T (atajo) o C (clásico). Cambia los conteos de pasos.
3. Copia el **límite** si vas a sacar una conclusión.
4. Enlaza la ficha, y el DOI si lo tiene. Son preprints: están publicados en Zenodo, sin revisión por pares.
5. Nombra al autor, Omar Said Duran. Es lo que pide la [licencia](../LICENSE.md).

Los sellos repiten el registro del laboratorio. «Demostrado en Lean» dice que allí hay una prueba formal, y
la ficha enlaza el archivo. Con `compila.py` puedes volver a compilar 17 archivos que no necesitan bibliotecas. Los demás
no se han compilado de nuevo para el zoo.

## Confusiones frecuentes

| Parece | Es |
|---|---|
| «Casi todos los vecinos se juntan» prueba Collatz. | No. Deja excepciones, y juntarse no es llegar a 1. |
| Se cerró el 98,84 % de Collatz. | Se cerró esa parte de las **familias**. Cada una de las 6800 pendientes es infinita. |
| Se cerró algún padre. | Ninguno. Los 6800 siguen abiertos. |
| Las clases módulo 2^k de la granja son los padres. | Son otro árbol, el de las parejas (n, n+1). |
| «Altura» significa una sola cosa. | Es el número de pasos de C hasta 1, o la coordenada k de la cadena. La ficha lo aclara. |
| λ es siempre lo mismo. | Es un ritmo de crecimiento en Pumas, Langostas y Lobas, y la carga E − 2O en Pingüinas y Flamencas. |
| Focas y Lurrus son animales que faltan. | Focas es el nombre antiguo de los Queltehues. Lurrus era un programa que reunía a Truchas y Grullas. |
| Un muro dice que Collatz es imposible. | Dice dónde se detiene **un** método. Algunos se rodearon después. |
| Un teorema de Lean con `↔ Collatz` demuestra Collatz. | Dice que dos preguntas son la misma. No contesta ninguna. |
| Si un cálculo agota su tope, hay un contraejemplo. | Es «no concluyente». El 3 también agota un tope de un paso. |
| La red de 45 pasos resuelve Collatz. | Lo reformula: que tenga un solo grupo equivale a la conjetura. |
| Las secuencias o los artículos están revisados por pares. | Los artículos son preprints. La OEIS revisa sus entradas, no los artículos. |
| La igualdad identitaria es un teorema. | La relación está definida y sus propiedades están demostradas. Que sea la mejor manera de mirar el problema es una **tesis** de Omar. |

## Preguntas y dónde se responden

| Pregunta | Ficha |
|---|---|
| ¿Por qué basta encontrar un número menor? | [Ratón](fichas/raton.md) |
| ¿Qué falta para cerrar un padre? | [Zorro](fichas/zorro.md) y [Avocetas](fichas/avocetas.md) |
| ¿Se juntan todos los vecinos? | [Martas](fichas/martas.md) y [Hienas](fichas/hienas.md) |
| ¿Hay filas de números con la misma altura? | [Alpacas](fichas/alpacas.md) y [Cóndoras](fichas/condoras.md) |
| ¿Cómo sería un contraejemplo? | [Corzas](fichas/corzas.md) |
| ¿Por qué no basta con que la media baje? | [Tigresas](fichas/tigresas.md) y [Cebras](fichas/cebras.md) |
| ¿Qué ideas fallaron? | [El foso](salas/7-el-foso.md) |
| ¿Por qué no basta un plazo, o una tabla? | [Los ocho muros](pabellones/muros.md) |
| ¿Qué quedó sin resolver? | [La sala de las puertas](pabellones/abiertas.md) |
| ¿Qué es la igualdad identitaria, paso a paso? | [La casa de los tres pisos](pabellones/pisos.md) |

## Comprobar

```text
python3 zoo/ejemplos.py raton       # recalcula un ejemplo
python3 zoo/ejemplos.py --sala 7    # los de una sala
python3 zoo/vitrinas.py muro5       # un ejemplo de los pabellones
python3 zoo/compila.py --laboratorio RUTA    # 17 archivos Lean, con un clon del laboratorio
python3 zoo/comprobar.py            # todo: censo, ejemplos, páginas, enlaces y traducción
```

Los ejemplos son comprobaciones finitas. Ilustran un resultado y no lo demuestran.

## Si vas a cambiar algo

Edita el original en español (`animales.json`, `pabellones.json`, `alas.json`, `recorridos.json` o `textos/`) y su traducción en
`textos/en/`, ejecuta `python3 zoo/generar.py` y después `python3 zoo/comprobar.py`. El comprobador compara los
números, los enlaces y el código de los dos idiomas. Las páginas de `fichas/`, `salas/`, `pabellones/`, `recorridos/`,
`dibujos/` y `en/` se generan. Aquí sólo entra trabajo ya publicado: primero el paper, después el zoo.
