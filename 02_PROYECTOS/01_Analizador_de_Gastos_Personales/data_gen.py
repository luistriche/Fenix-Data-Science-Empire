import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_financial_data():
    np.random.seed(42)
    rows = 500
    categories = {
        'Alimentación': (10, 100),
        'Transporte': (5, 50),
        'Suscripciones': (10, 30),
        'Ocio': (20, 200),
        'Salud': (50, 500),
        'Vivienda': (500, 1500)
    }
    
    data = []
    start_date = datetime.now() - timedelta(days=365)
    
    for i in range(rows):
        cat = np.random.choice(list(categories.keys()))
        min_val, max_val = categories[cat]
        amount = np.random.uniform(min_val, max_val)
        date = start_date + timedelta(days=np.random.randint(0, 365))
        data.append([date, cat, amount])
        
    df = pd.DataFrame(data, columns=['Fecha', 'Categoria', 'Monto'])
    df = df.sort_values('Fecha')
    df.to_csv('financial_data.csv', index=False)
    print("Dataset generado exitosamente: financial_data.csv")

if __name__ == "__main__":
    generate_financial_data()
