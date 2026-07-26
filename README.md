# Laboratorio 2 - Compiladores

## Video YT

https://youtu.be/HDDoe67TSDQ 

## Clonar repositorio
```
git clone https://github.com/GenserDev/Lab2-Compis.git
```
```
cd Lab2-Compis
```
## Por qué el archivo pass pasa

Las tres líneas de program_test_pass.txt combinan suma y multiplicación entre valores int y float. La regla de tipos exige que ambos operandos sean int o float, sin importar cuál de los dos sea; si alguno es float, el resultado se promueve a float. Como las tres expresiones cumplen esa condición, no se genera ningún error.

## Por qué el archivo no_pass no pasa

Cada línea de program_test_no_pass.txt rompe esa misma regla, pero por un motivo distinto: dividir un int entre un string, multiplicar por un string, restar un bool de un float, y sumar un string con un int. Ninguno de esos pares es de tipo int o float en ambos lados, así que las cuatro líneas fallan.

\
La diferencia entre el Visitor y el Listener al reportar esto es que el Visitor lanza una excepción en cuanto encuentra el primer error y ahí se detiene, por lo que solo muestra ese primero, mientras que el Listener en cambio acumula los errores en una lista y sigue recorriendo el árbol, así que termina mostrando los cuatro.

## Operaciones nuevas agregadas a la gramática

Se agregaron el módulo (%), al mismo nivel de precedencia que la multiplicación y la división, y los operadores relacionales y de igualdad (menor que, mayor que, menor o igual, mayor o igual, igual y distinto), con menor precedencia que la aritmética, igual que en la mayoría de lenguajes. Estos últimos siempre devuelven un valor booleano.

## Conflictos de tipo nuevos

Se agregaron tres reglas nuevas al sistema de tipos, una por cada operación agregada:
\
\
El módulo exige que ambos operandos sean enteros, a diferencia de la multiplicación y la división que aceptan cualquier combinación de int y float. Por ejemplo, 10 módulo 3.0 falla aunque 10 por 3.0 sea válido.
\
\
Los operadores relacionales (menor, mayor, menor o igual, mayor o igual) solo tienen sentido entre valores numéricos. Compararlos sobre strings o booleanos no está definido en este lenguaje, así que algo como comparar dos strings con menor falla.
\
\
Los operadores de igualdad aceptan comparar dos valores numéricos entre sí, o dos valores del mismo tipo concreto (string con string, bool con bool), pero comparar categorías distintas no tiene sentido, así que comparar un bool con un int falla.

