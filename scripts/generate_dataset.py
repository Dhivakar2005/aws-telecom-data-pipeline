import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# --------------------------------------------------
# Configuration
# --------------------------------------------------

np.random.seed(42)

NUM_RECORDS = 100_000

# --------------------------------------------------
# Master data
# --------------------------------------------------

subscribers = [
    f"SUB{i:05d}"
    for i in range(1, 10_001)
]

towers = [
    f"T{i:03d}"
    for i in range(1, 101)
]

regions = [
    "Chennai",
    "Coimbatore",
    "Madurai",
    "Trichy",
    "Salem",
    "Tiruppur",
    "Erode",
    "Tirunelveli"
]

network_types = ["4G", "5G"]

start_date = datetime(2026, 7, 1)

# --------------------------------------------------
# Generate records
# --------------------------------------------------

data = []

for i in range(NUM_RECORDS):

    subscriber = np.random.choice(subscribers)

    tower = np.random.choice(towers)

    region = np.random.choice(regions)

    network = np.random.choice(
        network_types,
        p=[0.55, 0.45]
    )

    timestamp = start_date + timedelta(
        minutes=int(
            np.random.randint(
                0,
                60 * 24 * 31
            )
        )
    )

    # ----------------------------------------------
    # Network characteristics
    # ----------------------------------------------

    if network == "5G":

        signal = np.random.normal(
            -68,
            8
        )

        latency = np.random.normal(
            25,
            8
        )

        packet_loss = np.random.uniform(
            0,
            1.5
        )

    else:

        signal = np.random.normal(
            -78,
            10
        )

        latency = np.random.normal(
            45,
            15
        )

        packet_loss = np.random.uniform(
            0,
            3
        )

    signal = round(
        signal,
        2
    )

    latency = max(
        1,
        round(latency, 2)
    )

    packet_loss = round(
        max(0, packet_loss),
        2
    )

    # ----------------------------------------------
    # Data usage
    # ----------------------------------------------

    data_usage = round(
        np.random.exponential(250) + 20,
        2
    )

    # ----------------------------------------------
    # Call duration
    # ----------------------------------------------

    call_duration = int(
        np.random.exponential(180)
    )

    # ----------------------------------------------
    # Dropped-call probability
    # ----------------------------------------------

    drop_probability = 0.02

    if signal < -85:
        drop_probability += 0.15

    if latency > 70:
        drop_probability += 0.10

    if packet_loss > 2:
        drop_probability += 0.10

    drop_probability = min(
        drop_probability,
        0.90
    )

    call_dropped = np.random.choice(
        [0, 1],
        p=[
            1 - drop_probability,
            drop_probability
        ]
    )

    # ----------------------------------------------
    # Store record
    # ----------------------------------------------

    data.append([
        subscriber,
        tower,
        region,
        timestamp,
        network,
        signal,
        latency,
        packet_loss,
        data_usage,
        call_duration,
        call_dropped
    ])


# --------------------------------------------------
# Create DataFrame
# --------------------------------------------------

columns = [
    "subscriber_id",
    "tower_id",
    "region",
    "timestamp",
    "network_type",
    "signal_strength_dbm",
    "latency_ms",
    "packet_loss_pct",
    "data_usage_mb",
    "call_duration_sec",
    "call_dropped"
]

df = pd.DataFrame(
    data,
    columns=columns
)

# --------------------------------------------------
# Save CSV
# --------------------------------------------------

output_file = "data/telecom_data.csv"

df.to_csv(
    output_file,
    index=False
)

# --------------------------------------------------
# Display information
# --------------------------------------------------

print()
print("=" * 50)
print("TELECOM DATASET GENERATED SUCCESSFULLY")
print("=" * 50)

print(f"Rows      : {len(df):,}")
print(f"Columns   : {len(df.columns)}")
print(f"File      : {output_file}")

print()
print("Columns:")
for column in df.columns:
    print(f" - {column}")

print()
print("First 5 records:")
print(df.head())

print()
print("Dataset shape:")
print(df.shape)

print()
print("=" * 50)