# Implementación de una jerarquía de clases para gestión de productos

La empresa necesita un sistema para gestionar diferentes tipos de productos. Cada producto tiene atributos comunes como nombre, precio y stock, pero también atributos específicos según su tipo. El sistema debe permitir agregar productos, consultar su información y manejar casos especiales como productos con stock limitado o precios promocionales.

## Informacion General

| Campo | Valor |
|-------|-------|
| **Tema** | Programación orientada a objetos |
| **Nivel** | junior-l1 |
| **Tipo** | practical |
| **Tiempo estimado** | 3-4 horas |

## Fases del Reto

### Fase 0: Configuración del Proyecto

**Objetivo:** Obtener el proyecto base funcional enviando el Código Base a un asistente de IA, que lo analizará, corregirá errores y generará un ZIP listo para usar.

**Tiempo estimado:** 15-30 minutos

**Instrucciones:**

- Asegúrate de tener instalado para ejecutar el proyecto: Un IDE o editor de código.
- Copia todo el contenido del campo **Código Base** de este reto — incluyendo el texto de instrucciones que aparece al inicio.
- Abre un asistente de IA (Claude en claude.ai, ChatGPT o Gemini — se recomienda Claude), pega el contenido copiado en el chat y envíalo.
- El asistente analizará los archivos, corregirá errores y generará un archivo ZIP descargable. Descárgalo y extráelo en la carpeta donde quieras trabajar.
- Verifica que el proyecto arranca sin errores.

**Entregable:** El proyecto compila/arranca sin errores.

<details>
<summary>Pistas de conocimiento</summary>

- Copia el Código Base completo incluyendo el texto de instrucciones al inicio — esas instrucciones le indican al asistente exactamente qué hacer con los archivos.
- Si el asistente no genera el ZIP automáticamente al terminar el análisis, escríbele: "genera el ZIP ahora".
- Si el proyecto tiene errores al arrancar, comparte el mensaje de error con el mismo asistente para que lo corrija.

</details>

### Fase 1: Definir la jerarquía de clases

**Objetivo:** Crear una estructura de clases que represente la jerarquía de productos.

**Tiempo estimado:** 1 hora

**Instrucciones:**

- Identifica los atributos comunes y específicos de los productos.
- Diseña una jerarquía de clases que incluya una clase base y al menos dos clases derivadas.

**Entregable:** Un diagrama de clases que muestre la jerarquía diseñada.

<details>
<summary>Pistas de conocimiento</summary>

- Piensa en cómo los productos comparten atributos pero también tienen diferencias.
- Recuerda que la herencia te permite reutilizar código.

</details>

### Fase 2: Implementar métodos para gestionar productos

**Objetivo:** Agregar métodos a las clases para manejar operaciones comunes como agregar productos y consultar su información.

**Tiempo estimado:** 1 hora

**Instrucciones:**

- Implementa métodos en la clase base y en las clases derivadas para agregar productos y consultar su información.
- Considera cómo manejar atributos específicos en las clases derivadas.

**Entregable:** Código que implementa los métodos para gestionar productos.

<details>
<summary>Pistas de conocimiento</summary>

- Recuerda que los métodos en las clases derivadas pueden sobrescribir los de la clase base.
- Piensa en cómo puedes hacer que los métodos sean flexibles para manejar diferentes tipos de productos.

</details>

### Fase 3: Manejo de casos especiales

**Objetivo:** Implementar lógica para manejar casos especiales como productos con stock limitado o precios promocionales.

**Tiempo estimado:** 1 hora

**Instrucciones:**

- Agrega lógica para manejar productos con stock limitado.
- Implementa métodos para aplicar precios promocionales a ciertos productos.

**Entregable:** Código que implementa la lógica para manejar casos especiales.

<details>
<summary>Pistas de conocimiento</summary>

- Piensa en cómo puedes representar restricciones de stock en tu diseño.
- Considera cómo puedes aplicar promociones de manera flexible.

</details>

## Dimensiones Evaluadas

- **queEs**: ¿Qué es una clase en POO y cómo se relaciona con los objetos?
- **paraQueSirve**: ¿Para qué sirve la herencia en la gestión de productos?
- **comoSeUsa**: ¿Cómo se implementan métodos en una jerarquía de clases?
- **erroresComunes**: ¿Qué error común puedes cometer al sobrescribir métodos en clases derivadas?
- **queDecisionesImplica**: ¿Qué decisiones implica implementar lógica para manejar productos con stock limitado?

## Criterios de Evaluacion

- Implementar una jerarquía de clases para representar diferentes tipos de productos.
- Agregar métodos para gestionar productos y consultar su información.
- Implementar lógica para manejar casos especiales como productos con stock limitado o precios promocionales.

---

*Reto generado automaticamente por Challenge Generator - Pragma*
