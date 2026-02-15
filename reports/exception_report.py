import pandas as pd
from core.db_connection import get_connection



def fetch_data():
    conn = get_connection()

    validation_query = "SELECT * FROM order_validation_view"
    anomaly_query = "SELECT * FROM order_anomaly_detection"
    sla_query = "SELECT * FROM processor_sla_analysis"

    validation_df = pd.read_sql(validation_query, conn)
    anomaly_df = pd.read_sql(anomaly_query, conn)
    sla_df = pd.read_sql(sla_query, conn)

    conn.close()

    return validation_df, anomaly_df, sla_df
 


def generate_summary(validation_df, anomaly_df, sla_df):

    total_orders = len(validation_df)
    valid_orders = len(validation_df[validation_df["validation_status"] == "Valid"])
    exceptions = total_orders - valid_orders
    exception_rate = round((exceptions / total_orders) * 100, 2)

    high_value_anomalies = len(anomaly_df[anomaly_df["anomaly_status"] == "High Value Anomaly"])

    high_risk_processors = sla_df[sla_df["breach_percentage"] > 50]

    # Risk Level Classification
    if exception_rate > 50:
        risk_level = "HIGH"
    elif exception_rate > 20:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    print("\n===== QUOTE-TO-CASH RISK INTELLIGENCE REPORT =====")
    print(f"Total Orders: {total_orders}")
    print(f"Valid Orders: {valid_orders}")
    print(f"Exceptions: {exceptions}")
    print(f"Exception Rate: {exception_rate}%")
    print(f"High Value Anomalies: {high_value_anomalies}")
    print(f"Overall Operational Risk Level: {risk_level}")

    # Revenue at Risk
    revenue_at_risk = validation_df[
        validation_df["validation_status"] != "Valid"
    ]["order_amount"].sum()

    print(f"Revenue At Risk: ${revenue_at_risk}")

    print("\nHigh Risk Processors:")
    if len(high_risk_processors) == 0:
        print("None")
    else:
        print(high_risk_processors[["processed_by", "breach_percentage"]].to_string(index=False))

    print("\nExecutive Insight:")
    if risk_level == "HIGH":
        print("Significant governance gaps detected. Immediate corrective controls recommended.")
    elif risk_level == "MEDIUM":
        print("Moderate compliance gaps identified. Process review suggested.")
    else:
        print("Operational controls are stable with minimal risk exposure.")


import matplotlib.pyplot as plt


def generate_dashboard(validation_df, sla_df):

    # Booking Status Distribution
    status_counts = validation_df["validation_status"].value_counts()

    plt.figure()
    status_counts.plot(kind="bar")
    plt.title("Booking Validation Status Distribution")
    plt.xlabel("Status")
    plt.ylabel("Count")
    plt.show()

    # SLA Breach % by Processor
    plt.figure()
    plt.bar(sla_df["processed_by"], sla_df["breach_percentage"])
    plt.title("SLA Breach Percentage by Processor")
    plt.xlabel("Processor")
    plt.ylabel("Breach %")
    plt.show()
