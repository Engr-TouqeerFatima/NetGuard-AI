
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="NetGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------
@st.cache_resource
def load_model():
    model_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "netguard_model.pkl"
    )
    return joblib.load(model_path)
    model = load_model()



# ---------------- FEATURE INFORMATION ----------------

feature_info = {
    "feature_0": ("Duration", "duration", "Connection duration in seconds.", "Identifies unusual connection duration."),
    "feature_1": ("Protocol Type", "protocol_type", "TCP, UDP or ICMP communication protocol.", "Identifies the communication protocol."),
    "feature_2": ("Network Service", "service", "Network service accessed by a connection.", "Identifies unusual service access."),
    "feature_3": ("Connection Flag", "flag", "Status or state of a network connection.", "Identifies abnormal connection states."),
    "feature_4": ("Source Bytes", "src_bytes", "Bytes sent from source to destination.", "Identifies unusual outgoing traffic."),
    "feature_5": ("Destination Bytes", "dst_bytes", "Bytes sent from destination to source.", "Identifies unusual incoming traffic."),
    "feature_6": ("Land Indicator", "land", "Indicates identical source and destination addresses and ports.", "Highlights unusual connection patterns."),
    "feature_7": ("Wrong Fragment", "wrong_fragment", "Number of malformed IP fragments.", "Identifies abnormal packet fragmentation."),
    "feature_8": ("Urgent Packets", "urgent", "Number of urgent packets.", "Highlights unusual urgent packet activity."),
    "feature_9": ("Hot Indicators", "hot", "Number of sensitive or suspicious operations.", "Identifies abnormal system activity."),
    "feature_10": ("Failed Login Attempts", "num_failed_logins", "Number of unsuccessful login attempts.", "Helps identify unauthorized access attempts."),
    "feature_11": ("Logged-in Status", "logged_in", "Indicates successful login status.", "Provides authentication information."),
    "feature_22": ("Connection Count", "count", "Connections to the same host in a recent time window.", "Detects repeated connection activity."),
    "feature_23": ("Service Connection Count", "srv_count", "Connections to the same service in a recent time window.", "Detects unusual service access."),
    "feature_24": ("SYN Error Rate", "serror_rate", "Percentage of connections with SYN errors.", "Identifies connection establishment anomalies."),
    "feature_25": ("Service SYN Error Rate", "srv_serror_rate", "SYN error percentage for the same service.", "Identifies service-level anomalies."),
    "feature_26": ("Connection REJ Error Rate", "rerror_rate", "Percentage of connections with REJ errors.", "Identifies connection rejection patterns."),
    "feature_27": ("Service REJ Error Rate", "srv_rerror_rate", "REJ error percentage for the same service.", "Detects service-level rejection patterns."),
    "feature_28": ("Same Service Rate", "same_srv_rate", "Percentage of connections to the same service.", "Measures service access consistency."),
    "feature_29": ("Different Service Rate", "diff_srv_rate", "Percentage of connections to different services.", "Helps identify service scanning."),
    "feature_30": ("Different Host Service Rate", "srv_diff_host_rate", "Same-service connections to different hosts.", "Identifies unusual cross-host activity."),
    "feature_31": ("Destination Host Count", "dst_host_count", "Connections to the same destination host.", "Detects concentrated destination traffic."),
    "feature_32": ("Destination Host Service Count", "dst_host_srv_count", "Connections to the same destination host and service.", "Identifies repeated service access."),
    "feature_33": ("Destination Host Same Service Rate", "dst_host_same_srv_rate", "Same-service connection percentage for a destination host.", "Measures repeated service access."),
    "feature_34": ("Destination Host Different Service Rate", "dst_host_diff_srv_rate", "Different-service connection percentage for a destination host.", "Helps identify service scanning."),
    "feature_35": ("Destination Host Same Source Port Rate", "dst_host_same_src_port_rate", "Connections using the same source port.", "Identifies repeated source-port patterns."),
    "feature_36": ("Destination Host Service Different Host Rate", "dst_host_srv_diff_host_rate", "Same-service connections across different hosts.", "Detects unusual cross-host activity."),
    "feature_37": ("Destination Host SYN Error Rate", "dst_host_serror_rate", "SYN error percentage for a destination host.", "Identifies destination-specific anomalies."),
    "feature_38": ("Destination Host Service SYN Error Rate", "dst_host_srv_serror_rate", "SYN error percentage for a destination host and service.", "Detects service-specific SYN errors."),
    "feature_39": ("Destination Host REJ Error Rate", "dst_host_rerror_rate", "REJ error percentage for a destination host.", "Identifies destination-specific rejection patterns."),
    "feature_40": ("Destination Host Service REJ Error Rate", "dst_host_srv_rerror_rate", "REJ error percentage for a destination host and service.", "Detects service-specific rejection patterns.")
}

feature_columns = list(feature_info.keys())
feature_names = {k: v[0] for k, v in feature_info.items()}










# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F7F2E8;
    color: #293447;
}

/* Main content */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E9DFCC;
    border-right: 1px solid #D5C8B2;
}

[data-testid="stSidebar"] * {
    color: #293447 !important;
}

/* Headings */
h1, h2, h3 {
    color: #263B53 !important;
}

/* Paragraphs */
p, label, span {
    color: #39465A;
}

/* KPI cards */
div[data-testid="stMetric"] {
    background-color: #FFFDF8;
    padding: 18px;
    border-radius: 13px;
    border: 1px solid #E5D9C6;
    box-shadow: 0 2px 7px rgba(65, 50, 30, 0.06);
}

/* Metric values */
div[data-testid="stMetricValue"] {
    color: #263B53;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    background-color: #FFFDF8;
    border-radius: 10px;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #FFFDF8;
    border: 1px solid #E5D9C6;
    border-radius: 10px;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background-color: #354F6B;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 8px 18px;
}
st.markdown(
    '<p style="color: black; font-size: 16px; font-weight: 500;">Upload a network traffic CSV containing the 31 selected model input features to generate predictions and analytics.</p>',
    unsafe_allow_html=True
)
.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #263B53;
    color: white;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #FFFDF8;
    border: 1px dashed #C9B99F;
    border-radius: 12px;
    padding: 12px;
}

/* Information boxes */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Select boxes */
[data-baseweb="select"] > div {
    background-color: #FFFDF8;
}
/* Upload information section */
[data-testid="stAlert"] {
    background-color: #000000 !important;
    border: 1px solid #000000 !important;
    border-radius: 10px !important;
}
/* Download button */
.stDownloadButton > button {
    background-color: #000000 !important;
    color: white !important;
    border: 1px solid #000000 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

.stDownloadButton > button:hover {
    background-color: #333333 !important;
    color: white !important;
    border: 1px solid #333333 !important;
}
/* Download button */
.stDownloadButton > button {
    background-color: #000000 !important;
    color: #FFF3D6 !important;
    border: 1px solid #000000 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

.stDownloadButton > button:hover {
    background-color: #333333 !important;
    color: #FFF3D6 !important;
    border: 1px solid #333333 !important;
}/* All download buttons, including Feature Dictionary */
.stDownloadButton button,
.stDownloadButton button p,
.stDownloadButton button span {
    background-color: #000000 !important;
    color: #FFF3D6 !important;
    border: 1px solid #000000 !important;
    border-radius: 8px !important;
}

.stDownloadButton button:hover {
    background-color: #333333 !important;
    color: #FFF3D6 !important;
}
[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #FFF3D6 !important;
    opacity: 1 !important;
}
/* Dividers */
hr {
    border-color: #DED2BE;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🛡️ NetGuard AI")
st.sidebar.caption("Network Intrusion Detection System")
st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN NAVIGATION",
    [
        "Dashboard",
        "Project Knowledge",
        "Network Prediction"
    ]
)

submenu = None

if page == "Project Knowledge":
    st.sidebar.divider()
    submenu = st.sidebar.radio(
        "PROJECT KNOWLEDGE",
        [
            "Dataset Overview",
            "31 Selected Features",
            "Why Random Forest?",
            "Classification Classes",
            "Model Evaluation",
            "Business Intelligence"
        ]
    )

st.sidebar.divider()
st.sidebar.caption("Machine Learning | Cybersecurity | BI")
st.sidebar.caption("Educational Research Prototype")

# ---------------- REUSABLE PREDICTION FUNCTION ----------------

def classify_data(data):
    missing = [c for c in feature_columns if c not in data.columns]

    if missing:
        st.error(
            "The uploaded CSV is missing required model columns: "
            + ", ".join(missing)
        )
        st.info(
            "Please upload a CSV containing the original 31 feature columns "
            "such as feature_0, feature_1 and feature_2."
        )
        return

    # Keep original feature IDs for the trained model
    X = data[feature_columns].copy()

    # Predict using the existing trained model
    predictions = model.predict(X)

    # Rename columns only for display
    results = data.rename(columns=feature_names).copy()

    results["Prediction"] = predictions
    results["Traffic Class"] = pd.Series(predictions).map({
        0: "Normal",
        1: "Attack"
    }).values

    total = len(results)
    normal = int((predictions == 0).sum())
    attack = int((predictions == 1).sum())

    normal_pct = normal / total * 100 if total else 0
    attack_pct = attack / total * 100 if total else 0

    st.subheader("Network Traffic Intelligence")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Records", f"{total:,}")
    c2.metric("Normal Traffic", f"{normal:,}")
    c3.metric("Attack Traffic", f"{attack:,}")
    c4.metric("Attack Percentage", f"{attack_pct:.2f}%")

    st.divider()

    st.subheader("Traffic Analysis")

    left, right = st.columns(2)

    with left:
        st.markdown("**Normal vs Attack Records**")
        chart = pd.DataFrame({
            "Traffic Class": ["Normal", "Attack"],
            "Records": [normal, attack]
        })
        st.bar_chart(chart.set_index("Traffic Class"))

    with right:
        st.markdown("**Traffic Percentage Distribution**")
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.pie(
            [normal, attack],
            labels=["Normal", "Attack"],
            autopct="%1.1f%%",
            startangle=90
        )
        ax.axis("equal")
        st.pyplot(fig)
        plt.close(fig)

    st.caption(
        f"Normal traffic: {normal_pct:.2f}% | "
        f"Attack traffic: {attack_pct:.2f}%"
    )

    st.divider()

    st.subheader("Classified Network Traffic")
    st.write("All model input columns are displayed using meaningful names.")

    st.dataframe(results, use_container_width=True)

    csv = results.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Classified Results",
        data=csv,
        file_name="netguard_predictions.csv",
        mime="text/csv"
    )

# ==========================================================
# DASHBOARD PAGE
# ==========================================================

if page == "Dashboard":

    st.title("🛡️ NetGuard AI")
    st.subheader("Intelligent Network Intrusion Detection")
    st.write(
        "Machine learning-based classification of network connections "
        "into normal and attack traffic."
    )

    st.info(
        "Upload a network traffic CSV containing the 31 selected "
        "model input features to generate predictions and analytics."
    )

    uploaded = st.file_uploader(
        "Upload Network Traffic CSV",
        type=["csv"],
        key="dashboard_file"
    )

    if uploaded is not None:
        try:
            data = pd.read_csv(uploaded)
            classify_data(data)
        except Exception as e:
            st.error(f"Unable to process the file: {e}")

    else:
        st.subheader("Project Highlights")

        a, b, c = st.columns(3)
        a.metric("Selected Features", "31")
        b.metric("Decision Trees", "100")
        c.metric("Classification Classes", "2")

        st.markdown("""
        - **Machine Learning:** Random Forest Classifier
        - **Dataset:** Historical KDD Cup 1999
        - **Task:** Binary network traffic classification
        - **Output:** Normal or Attack
        """)

# ==========================================================
# PROJECT KNOWLEDGE PAGE
# ==========================================================

elif page == "Project Knowledge":

    st.title("📚 Project Knowledge")

    if submenu == "Dataset Overview":

        st.header("KDD Cup 1999 Dataset")

        st.write("""
        NetGuard AI uses the historical KDD Cup 1999 dataset for
        educational network intrusion detection research.

        The dataset contains network connection records representing
        normal activities and different categories of attacks.
        """)

        st.metric("Selected Model Input Features", "31")

        st.warning(
            "This is a historical benchmark dataset, not a live feed "
            "of current network traffic."
        )

    elif submenu == "31 Selected Features":

        st.header("31 Selected Network Features")

        st.write(
            "The following table explains each selected input feature, "
            "its original KDD name and its purpose in intrusion detection."
        )

        rows = []

        for feature_id, details in feature_info.items():
            rows.append({
                "Feature Name": details[0],
                "Original KDD Column": details[1],
                "Description": details[2],
                "Why It Matters": details[3]
            })

        feature_df = pd.DataFrame(rows)

        st.dataframe(
            feature_df,
            use_container_width=True,
            hide_index=True
        )

        st.success("Total selected input features: 31")

        st.download_button(
            "Download Feature Dictionary",
            feature_df.to_csv(index=False).encode("utf-8"),
            "netguard_31_features.csv",
            "text/csv"
        )

    elif submenu == "Why Random Forest?":

        st.header("Why Random Forest Classifier?")

        st.write("""
        Random Forest is a supervised ensemble learning algorithm.
        It combines predictions from multiple decision trees to produce
        a final classification.
        """)

        st.metric("Number of Decision Trees", "100")

        st.subheader("Why It Was Selected")

        reasons = [
            ("Ensemble Learning", "Combines multiple decision trees rather than relying on a single tree."),
            ("Nonlinear Patterns", "Can capture complex relationships in network traffic."),
            ("Feature Interactions", "Learns patterns involving combinations of input features."),
            ("Mixed Input Types", "Works with numerical values and one-hot encoded categorical features."),
            ("Class Balancing", "The configured balanced class weights help address class imbalance."),
            ("Feature Importance", "Can provide feature-importance information for model interpretation.")
        ]

        for heading, description in reasons:
            with st.expander(heading):
                st.write(description)

        st.subheader("Model Configuration")

        config = pd.DataFrame({
            "Parameter": [
                "Algorithm",
                "Number of Trees",
                "Random State",
                "Class Weight",
                "Learning Type",
                "Task"
            ],
            "Configuration": [
                "Random Forest Classifier",
                "100",
                "42",
                "Balanced",
                "Supervised Learning",
                "Binary Classification"
            ]
        })

        st.dataframe(config, hide_index=True, use_container_width=True)

        st.info(
            "These are the configured model settings. Random Forest is "
            "a suitable approach for this project, but claiming it is "
            "the best requires comparison with other algorithms."
        )

    elif submenu == "Classification Classes":

        st.header("Binary Traffic Classification")

        left, right = st.columns(2)

        with left:
            st.success("### Class 0 — Normal")
            st.write("Legitimate network connections classified as normal.")

        with right:
            st.error("### Class 1 — Attack")
            st.write(
                "Attack-related connections. Multiple attack categories "
                "are grouped into one class."
            )

        st.divider()

        st.subheader("Why Binary Classification?")

        st.write("""
        This project focuses on distinguishing normal network activity
        from attack-related activity. It does not identify the individual
        attack family in its final prediction.
        """)

        class_df = pd.DataFrame({
            "Class Label": [0, 1],
            "Class Name": ["Normal", "Attack"],
            "Meaning": [
                "Legitimate network traffic",
                "Attack-related network traffic"
            ]
        })

        st.dataframe(class_df, hide_index=True, use_container_width=True)

    elif submenu == "Model Evaluation":

        st.header("Model Evaluation")

        st.write("""
        Model performance should be assessed using several classification
        metrics, rather than accuracy alone.
        """)

        metrics = [
            ("Accuracy", "Overall proportion of correct predictions."),
            ("Precision", "How many predicted attacks were actually attacks."),
            ("Recall", "How many actual attacks were detected."),
            ("F1-score", "Balance between precision and recall."),
            ("Confusion Matrix", "Shows correct and incorrect predictions by class.")
        ]

        for heading, explanation in metrics:
            with st.expander(heading):
                st.write(explanation)

        st.warning(
            "Upload predictions are not a substitute for evaluation against "
            "known ground-truth labels."
        )

    elif submenu == "Business Intelligence":

        st.header("Business Intelligence & Network Analytics")

        st.write("""
        Business Intelligence converts classification outputs into
        understandable metrics and visual insights.
        """)

        bi = pd.DataFrame({
            "KPI": [
                "Total Network Records",
                "Normal Traffic",
                "Attack Traffic",
                "Attack Percentage",
                "Normal Percentage"
            ],
            "Business Meaning": [
                "Total connections analysed",
                "Connections classified as normal",
                "Connections classified as attacks",
                "Share of records classified as attacks",
                "Share of records classified as normal"
            ]
        })

        st.dataframe(bi, hide_index=True, use_container_width=True)

        st.info(
            "Upload your traffic CSV on the Dashboard page to calculate "
            "actual KPI values and display charts."
        )

# ==========================================================
# NETWORK PREDICTION PAGE
# ==========================================================

elif page == "Network Prediction":

    st.title("🔍 Network Traffic Prediction")

    st.write("""
    Upload a CSV containing the 31 selected model input columns.
    The trained model will classify each record as Normal or Attack.
    """)

    uploaded = st.file_uploader(
        "Choose Network Traffic CSV",
        type=["csv"],
        key="prediction_file"
    )

    if uploaded is not None:

        try:
            data = pd.read_csv(uploaded)

            st.subheader("Uploaded Data Preview")
            st.dataframe(
                data.rename(columns=feature_names).head(),
                use_container_width=True
            )

            if st.button("Run Intrusion Detection", type="primary"):

                classify_data(data)

        except Exception as e:
            st.error(f"Unable to process the file: {e}")

st.sidebar.divider()
st.sidebar.caption("NetGuard AI | Educational ML Project")
