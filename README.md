\# SaaS Financial Data Pipeline 🚀



\## Contexto del Proyecto

Este proyecto simula la construcción de un \*\*Single Source of Truth (SSOT)\*\* financiero para una empresa SaaS. El objetivo es reconciliar datos de ventas (CRM) con facturación real (ERP) para calcular métricas críticas como MRR y Revenue Leakage.



\## Arquitectura (AWS)

1\. \*\*S3\*\*: Almacenamiento de datos crudos (Raw Layer).

2\. \*\*AWS Glue\*\*: Catálogo de datos y esquema automático.

3\. \*\*Amazon Athena\*\*: Motor de consultas SQL para lógica de negocio.

4\. \*\*Looker Studio\*\*: Dashboard de visualización financiera.



\## Cómo ejecutarlo

1\. Corre `scripts/data\_generator.py` para generar los archivos `crm\_export.csv` y `erp\_export.csv`.

2\. Sube los archivos a un bucket de S3.

3\. Ejecuta el SQL en `sql/athena\_reconciliation.sql` para generar la vista de auditoría.

![Dashboard Preview](docs/screenshot_dashboard_looker_studio.png)