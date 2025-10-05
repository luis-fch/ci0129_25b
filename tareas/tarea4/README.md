# Tarea 4

## Uso

El programa fue escrito y probado en la página de SWISH: <https://swish.swi-prolog.org/>

Para hacer las consultas, tiene que escoger la opción `Create a Program`, luego simplemente copie y pegue el contenido del archivo `tarea4.pl` en la interfaz de SWISH.

Las consultas se ejecutan en la consola de la parte inferior derecha de la pantalla, donde dice `?-`.

En algunos casos es necesario darle a la opción `Next` en repetidas ocaciones para ver todas las respuestas. También es posible usar `10`, `100` o `1000` en lugar de `Next` para ver más respuestas a la vez.

### Ejemplos de consultas

- ¿Puede Angie comer especial de lomito con arroz?

```prolog
puede_comer_cliente(angie, especial(lomito, arroz)).
```

- ¿Especial de hongos con hongos tiene hongos?

```prolog
contiene_ingrediente(especial(hongos, hongos), hongos).
```

- ¿Qué puede comer Carlos?

```prolog
platillos_para(carlos, X).
```

- ¿Cuáles platillos tienen fresas?

```prolog
platillo_con_ingrediente(fresas, X).
```

- ¿Qué hay para un vegetariano con arroz?

```prolog
especial_vegetariano(arroz, X).
```

- ¿Puede Luis comer pasta básica?

```prolog
puede_comer_cliente(luis, pasta_basica).
```

- ¿Qué platillos vegetarianos hay?

```prolog
platillo_vegetariano(X).
```

- ¿Puede Israel comer hongos al horno?

```prolog
puede_comer_cliente(israel, hongos_horno).
```

## Estudiantes

- Luis Fonseca C03035.
- Arianna Leiton C24214.
