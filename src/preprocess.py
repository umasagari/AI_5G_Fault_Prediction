import pandas as pd

from sklearn.preprocessing import StandardScaler



def load_and_preprocess(file_path):

    df = pd.read_csv(file_path)

    df['timestamp'] = pd.to_datetime(df['timestamp'])

    X = df[['latency', 'throughput', 'packet_loss', 'rsrp', 'rsrq', 'jitter']]

    y = df['fault']

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, scaler


