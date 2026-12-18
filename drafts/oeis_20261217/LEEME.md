# OEIS: Irvine publica A398793 y A398794 — 17-12-2026

Leído el 17-12-2026 a las 21:00 (UTC−3) con `fmt=text` y en las páginas
públicas `history?seq=`. Correos de OEIS del mismo día, 19:47–19:49 (UTC−3).
[Correcciones enviadas el 10-12](../CORRECCIONES_OEIS_20261210.md) ·
[Estado OEIS](../ARSENAL.md)

| Ficha | Revisión publicada | Qué hizo Sean A. Irvine |
|---|---|---|
| A398793 | #19, Dec 17 2026 17:47:49 EST | En #18 cambió un comentario (abajo) y quitó la línea `%E Comments edited by _Omar Said_, Dec 10 2026`; en #19 la aprobó |
| A398794 | #16, Dec 17 2026 17:49:13 EST | En #15 quitó la misma línea `%E`; en #16 la aprobó. Nota: «New enough I'll let you get away with the comment changes.» |
| A398792 | sigue publicada la #11; borrador #18 `proposed` | Sin cambios desde Jason Yuen (12-12) |

Capturas literales: [A398793](A398793_r19_fmt_text.txt) y
[A398794](A398794_r16_fmt_text.txt).

## Cotejo con lo enviado

Por script, contra los bloques de
[CORRECCIONES_OEIS_20261210.md](../CORRECCIONES_OEIS_20261210.md):

- A398793: el comentario de la familia (2^j−2, 2^j−1) está publicado
  literalmente.
- A398794: el comentario del multiplicador (1+q)/4 está publicado
  literalmente; el de la relación con 3x+1 también, con «in the comment
  above» en lugar de «in A398794», como se envió.
- Único cambio de texto de Irvine, en A398793:

```text
Enviado:   ... Since A398792(n)/2^n -> 1, Sum_{k>=1} a(k)/2^(k+1) = 1. ...
Publicado: ... If A398792(n)/2^n -> 1 (not established; A398792(30)/2^30 is only about 0.43), then Sum_{k>=1} a(k)/2^(k+1) = 1. ...
```

Su cifra es correcta: con los datos publicados de A398792,
A398792(30)/2^30 = 462857658/2^30 = 0,431070.

## Cupos y candidatas de Codex (17-12, más tarde)

- **Cupos:** el encabezado de OEIS en la sesión del usuario mostraba
  `My Drafts (1)`, la ficha A398792. Con el límite de tres ediciones
  activas, quedan **dos libres**.
- **Datos:** [cotejo_candidatas_codex.py](cotejo_candidatas_codex.py) es una
  implementación propia, distinta de las dos de `calcular.py`. Se ejecutó con
  `python3 -I cotejo_candidatas_codex.py 100000 <laboratorio>/depuracion/oeis20261215`.
  Coincide en los 99 999 términos de la primera fecha (máximo 135) y en los
  6240 de la segunda serie.
- **Búsqueda en OEIS del 17-12:** sin resultados para los 26 primeros
  términos de la primera, para el tramo 7,5,6,4,5,59,56,4,8 ni para los
  12 primeros de la segunda. Una búsqueda no demuestra novedad.
- **Familia 64t+15:** comprobada a mano. Los seis pasos llevan a
  81t+20 = T(54t+13), sin bajar de n. La segunda serie es infinita.
- **La condición j ≤ i es esencial:**
  [sin_restriccion_j.py](sin_restriccion_j.py) quita la condición. El valor
  pasa a ser 1 siempre que n esté en la trayectoria de un menor: 5 = T(3),
  y 31 aparece en la de 27. Cambian 24 555 de los 99 999 términos. Conviene
  decirlo en un comentario, ante una objeción de restricción arbitraria.
- **Falta para enviarlas:** comentarios con la motivación, enlaces (DOI de
  Gatas y Ratón, b-file), programa y keywords. El README del laboratorio
  sólo da nombre, offset, datos, ejemplo y referencias cruzadas.

## Envío (17-12, 19:40–19:48 EST)

Con el visto bueno del usuario, desde su sesión de Chrome:

| Ficha | Qué es | b-file en OEIS | Estado |
|---|---|---|---|
| **A403797** | Visita de un menor antes del descenso, la segunda candidata de Codex. Texto: [PROPUESTA_VISITA_ANTES_DEL_DESCENSO.md](PROPUESTA_VISITA_ANTES_DEL_DESCENSO.md) | `b403797_1.txt`, n = 1..6240; copia local [b403797.txt](b403797.txt), igual a `b_antes_del_descenso.txt` del laboratorio | #4 `proposed` |
| **A403798** | Menor par de igual altura para cada tiempo de encuentro, preparada el 10-12. Texto: [PROPUESTA_PRIMER_ENCUENTRO.md](../oeis_20261210/PROPUESTA_PRIMER_ENCUENTRO.md) | `b403798_1.txt`, n = 3..435; igual a [b_primer_encuentro_A078417.txt](../oeis_20261210/b_primer_encuentro_A078417.txt) | #4 `proposed` |

- **Texto guardado:** coincide con el preparado. Se comparó por SHA-256 de los
  datos y del resto de los campos. Los datos se comparan unidos, porque OEIS
  puede partirlos en líneas `%S/%T/%U`. Lo único que añadió OEIS es la línea
  `%H` del b-file y la palabra clave `changed`.
- **b-files:** los del servidor son idénticos byte a byte a los locales
  (66 853 y 4814 bytes).
- **Recomprobación de A403798 antes de enviarla:** una búsqueda exhaustiva
  nueva hasta 10^9 (526 051 204 pares de igual altura) coincide en los 433
  valores de n = 3..435. El primer n que no aparece es 436. El programa de la
  ficha reproduce los 57 términos mostrados.
- **Cupos:** `My Drafts (3)`: A398792 #18, A403797 y A403798, las tres
  `proposed`. No queda ninguno libre.
- La primera candidata de Codex, la primera fecha de visita, no se envió:
  para 2 ≤ n ≤ 10^5 coincide con el tiempo de caída A126241(n) salvo en los
  términos de A403797 ([propuesta](PROPUESTA_VISITA_ANTES_DEL_DESCENSO.md)).

A398792 no se tocó.
