import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()
num_customers = 100

# 1. GENERAR DATOS DEL CRM (Oportunidades de Venta)
crm_data = []
plans = {'Basic': 50, 'Pro': 150, 'Enterprise': 500}

for i in range(num_customers):
    customer_id = f"CUST-{1000 + i}"
    plan = random.choice(list(plans.keys()))
    mrr = plans[plan]
    
    crm_data.append({
        'opp_id': f"OPP-{2000 + i}",
        'customer_id': customer_id,
        'customer_name': fake.company(),
        'plan_type': plan,
        'contract_mrr': mrr,
        'start_date': fake.date_between(start_date='-1y', end_date='today'),
        'status': 'Closed Won'
    })

df_crm = pd.DataFrame(crm_data)

# 2. GENERAR DATOS DEL ERP (Facturación Real)
# Aquí introduciremos "ruido" para que tengas qué limpiar
erp_data = []

for index, row in df_crm.iterrows():
    # Simulamos que el 10% de las facturas tienen montos distintos al contrato (error humano)
    monto_facturado = row['contract_mrr']
    if random.random() < 0.10:
        monto_facturado += random.uniform(-10, 10) # Discrepancia
        
    # Simulamos que el 5% de las ventas aún no se facturan (reconciliación pendiente)
    if random.random() > 0.05:
        erp_data.append({
            'invoice_id': f"INV-{5000 + index}",
            'opp_id': row['opp_id'], # FK para el join
            'billing_date': row['start_date'] + timedelta(days=2),
            'amount_paid': round(monto_facturado, 2),
            'currency': 'USD',
            'payment_status': random.choice(['Paid', 'Paid', 'Paid', 'Pending'])
        })

df_erp = pd.DataFrame(erp_data)

# 3. GUARDAR ARCHIVOS PARA SUBIR A S3
df_crm.to_csv('crm_export.csv', index=False)
df_erp.to_csv('erp_export.csv', index=False)

print("✅ Archivos 'crm_export.csv' y 'erp_export.csv' generados con éxito.")
print(f"Total CRM: {len(df_crm)} | Total ERP: {len(df_erp)}")