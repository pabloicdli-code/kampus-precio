# Kampus+ | Sugeridor de precio de materiales académicos usados

App web que sugiere un precio de reventa para un material académico usado (libros, útiles, laptops, lectores electrónicos). Es el módulo de machine learning de Kampus+, un marketplace universitario de compraventa entre estudiantes.

- App publicada: https://kampus-precio-upc.streamlit.app/
- Página de Kampus+: https://pabloicdli-code.github.io/kampus-landing/

## Cómo funciona

1. El usuario elige categoría, marca, estado (1 a 5) y quién paga el envío.
2. La app convierte esas opciones en las 87 columnas con las que se entrenó el modelo.
3. Un Random Forest predice log(1 + precio) y la app lo revierte a dólares.
4. Se muestra el precio sugerido en US$ y S/ (tipo de cambio 3,75) y un rango de más o menos 25 %.

## Archivos

| Archivo | Qué contiene |
|---|---|
| `app.py` | La app: formulario, cálculo y resultado |
| `modelo.joblib` | Modelo entrenado (Random Forest, 150 árboles, profundidad 14), lista de columnas y opciones de cada campo |
| `requirements.txt` | Librerías y versiones que instala Streamlit |

## Datos y modelo

- Datos: Mercari Price Suggestion Challenge (Kaggle): https://www.kaggle.com/c/mercari-price-suggestion-challenge
- De 1 482 535 anuncios se conservaron 22 562 de material académico (kampus_mercari_limpio.csv).
- Evaluación con 20 % de examen: error promedio (MAE) de US$ 23,24 frente a US$ 29,75 de la regla actual (promedio de la categoría y estado), 21,9 % menos error.

## Ejecutar en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

Requiere Python 3.13.

## Limitaciones

Precios de EE. UU. (2017 a 2018), sin título ni descripción del producto. El resultado es una referencia; el vendedor decide el precio final.

## Equipo

Grupo 2, Comunidad Digital III, UPC (2026): Chinchay Morales, Giuliana Cristina; Chucas Lucero, Stefany Brighite; Cieza de León Ilioukhin, Pablo Ilia; Sarmiento Cachay, Arisbeth Jhossany Sashenka; Sotillo Melgar, Giovanni Sebastián.
