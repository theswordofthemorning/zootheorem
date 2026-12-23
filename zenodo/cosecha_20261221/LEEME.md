# Cinco preprints de Collatz del 21 de diciembre de 2026

Omar Javier Said Duran · [ORCID](https://orcid.org/0009-0009-1418-2558)

Cada DOI de la tabla identifica la versión 1 de un preprint de acceso abierto. El 21 de diciembre de 2026 se comprobó que el DOI de versión y el de concepto de cada trabajo llevaban a la misma ficha. En cada carpeta, `deposito.json` incluye ambos DOI, los enlaces de descarga, los tamaños y las huellas MD5 y SHA-256. El texto y las tablas se distribuyen bajo CC BY 4.0 y el código bajo Apache 2.0.

| Tema | DOI de versión | Archivos locales | Módulos Lean | Consultas de axiomas |
|---|---|---|---:|---:|
| Plazos óptimos para preimágenes | [10.5281/zenodo.25499827](https://doi.org/10.5281/zenodo.25499827) | [PDF](plazos/said-duran-2026-deadlines.pdf) · [Reproducción](plazos/supplement/README.md) · [Huellas](plazos/deposito.json) | 22 | 68 |
| Primer encuentro con la órbita de un entero menor | [10.5281/zenodo.25501036](https://doi.org/10.5281/zenodo.25501036) | [PDF](encuentros/said-duran-2026-meetings.pdf) · [Reproducción](encuentros/supplement/README.md) · [Huellas](encuentros/deposito.json) | 7 | 17 |
| Ganancia máxima en el árbol inverso | [10.5281/zenodo.25500472](https://doi.org/10.5281/zenodo.25500472) | [PDF](ganancia/said-duran-2026-gain.pdf) · [Reproducción](ganancia/supplement/README.md) · [Huellas](ganancia/deposito.json) | 5 | 18 |
| Bloques sincronizados en escalas diádicas | [10.5281/zenodo.25501296](https://doi.org/10.5281/zenodo.25501296) | [PDF](bloques/said-duran-2026-blocks.pdf) · [Reproducción](bloques/supplement/README.md) · [Huellas](bloques/deposito.json) | 8 | 21 |
| Residuos relativos de los relojes | [10.5281/zenodo.25501594](https://doi.org/10.5281/zenodo.25501594) | [PDF](relojes/said-duran-2026-clocks.pdf) · [Reproducción](relojes/supplement/README.md) · [Huellas](relojes/deposito.json) | 9 | 21 |

## Alcance de las verificaciones

Se extrajo cada ZIP, se comprobaron sus huellas y se reprodujeron las salidas de los verificadores. Se recompilaron los módulos con Lean 4.32.2 y se revisaron las listas de axiomas. El número de consultas corresponde a cada paquete y puede incluir dependencias compartidas.

- **Plazos óptimos para preimágenes.** Reducción y umbrales de 17 y 18 impares. El constructor y los ejemplos se comprueban aparte.
- **Primer encuentro con la órbita de un entero menor.** Empates, preparación y alineación de estados. Las cotas de densidad son demostraciones escritas. La aplicación a 6.800 clases incorpora un censo finito.
- **Ganancia máxima en el árbol inverso.** Separación e identidades algebraicas. La renovación se demuestra en el texto. Se recalcularon con enteros los histogramas de las profundidades 1, 10, 12, 16 y 30.
- **Bloques sincronizados en escalas diádicas.** Tabla de 2.187 recorridos, momentos y cota de destinos costosos. El paso a los orígenes, la suma armónica y la obstrucción de radio fijo se justifican por escrito.
- **Residuos relativos de los relojes.** Lema cíclico bajo hipótesis explícitas. La extensión a grupos finitos y la aplicación a clases de reunión están en el texto. Las frecuencias se condicionan a la clase elegida.

## Cotejo de las descargas

Las diez descargas públicas coincidieron byte a byte con los originales. Los cinco suplementos incluyen 109 archivos con huellas SHA-256 en sus listas internas. Las fuentes están extraídas en cada carpeta y Git omite los ZIP.

El cotejo local usa el ZIP cuando está presente y siempre comprueba los archivos de la lista interna. La opción `--publico` añade las descargas anónimas, las fichas de Zenodo y la resolución de los DOI de versión. Para repetir el cotejo, ejecuta estos comandos desde la carpeta de este índice con Python 3.10 o posterior.

```sh
python3 -B verificar.py
python3 -B verificar.py --publico
```

Las comprobaciones de integridad permiten reproducir los archivos. Una revisión matemática independiente sigue siendo útil para los argumentos escritos.
