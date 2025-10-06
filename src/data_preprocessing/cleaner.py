import pandas as pd

def load_and_clean_data(filepath):
    df = pd.read_csv(filepath)

    #Drop null values
    df = df.dropna()

    #Create binary target
    df['target'] = df['condition'].apply(lambda x : 1 if x > 0 else 0)
    df.drop(columns=['condition'], axis=1)

    return df