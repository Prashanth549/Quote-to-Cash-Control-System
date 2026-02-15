from reports.exception_report import fetch_data, generate_summary, generate_dashboard


def main():
    validation_df, anomaly_df, sla_df = fetch_data()
    generate_summary(validation_df, anomaly_df, sla_df)
    generate_dashboard(validation_df, sla_df)



if __name__ == "__main__":
    main()
