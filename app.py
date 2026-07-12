import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(page_title="Enterprise Knowledge AI", layout="wide", page_icon="🧠")

# Title and description
st.title("🧠 Enterprise Knowledge Management AI")
st.markdown("Your institutional memory, powered by an internal knowledge graph built from internal documents, Slack, code, and meetings.")

# Sidebar navigation
menu = st.sidebar.selectbox(
    "Navigate", 
    ["💬 Ask a Question", "🕸️ Knowledge Graph", "⚠️ Staleness Monitor", "🚧 Knowledge Gaps & Routing"]
)

# Mock data for demonstration
mock_experts = {
    "Kubernetes": "Alice Chen",
    "Authentication": "Bob Smith",
    "Data Pipeline": "Charlie Davis",
    "Frontend": "Diana Prince",
    "Legacy Billing": "Evan Wright"
}

def process_query(query):
    # 1. Intent Classification
    query_lower = query.lower()
    if "who" in query_lower:
        intent = "Expert Finding"
    elif "how" in query_lower:
        intent = "Process Lookup"
    elif "why" in query_lower:
        intent = "Decision Archaeology"
    elif "status" in query_lower or "state" in query_lower:
        intent = "Status Inquiry"
    else:
        intent = "Factual Lookup"

    st.subheader(f"🔍 Intent Classified as: {intent}")
    
    # 2. Answer Generation
    st.markdown("### 📖 Answer")
    st.info(f"Based on the knowledge graph, here is the synthesized information regarding: *{query}*")
    
    with st.expander("📝 Source & Confidence"):
        st.write("**Source:** `Architecture Decision Record (ADR) #042` / `Slack thread #eng-backend (Oct 12, 2025)`")
        st.write("**Confidence:** AUTHORITATIVE")
        st.write("**Last Updated:** 2 months ago")
        
    with st.expander("👥 Who to ask for more context"):
        st.write(f"**Expert:** {mock_experts.get('Kubernetes', 'Alice Chen')} (Node: PERSON_IS_EXPERT_IN Concept)")
        
    with st.expander("⚠️ Conflicts & Gaps"):
        st.warning("**Conflict:** `Process_v2.md` suggests a different workflow than `Slack thread #eng-backend`.")
        st.error("**Knowledge Gap:** The exact rollback procedure for this process isn't fully documented. Flagged for `Alice Chen`.")

# --- Pages ---
if menu == "💬 Ask a Question":
    st.header("Ask the Knowledge Graph")
    st.markdown("Ask anything about our projects, decisions, processes, or people.")
    
    query = st.text_input("What do you want to know?", placeholder="e.g., Why did we migrate to Kubernetes?")
    
    if st.button("Search"):
        if query:
            process_query(query)
        else:
            st.warning("Please enter a question.")

elif menu == "🕸️ Knowledge Graph":
    st.header("Knowledge Graph Explorer")
    tab1, tab2, tab3, tab4 = st.tabs(["Entities", "Relationships", "Recent Activity", "Ingestion Rules"])
    
    with tab1:
        st.write("### Tracked Entities")
        entities_df = pd.DataFrame({
            "Type": ["PERSON", "PROJECT", "DECISION", "PROCESS", "SYSTEM", "ARTIFACT"],
            "Count": [142, 35, 89, 54, 28, 112],
            "Status": ["Active", "Active", "Archived", "Active", "Active", "Active"]
        })
        st.dataframe(entities_df)
        
    with tab2:
        st.write("### Relationship Types")
        st.markdown("""
        - `Person` OWNS/CONTRIBUTES_TO `Project`/`System`/`Artifact`
        - `Decision` SUPERSEDES previous `Decision`
        - `Process` DEPENDS_ON `System`
        - `Person` IS_EXPERT_IN `Concept`/`System`
        - `Project` USES `System`/`Concept`
        """)
        
    with tab3:
        st.write("### Recent Ingestions")
        st.markdown("""
        - **10 mins ago:** Indexed `PRD_v3.pdf` (Project Apollo)
        - **2 hours ago:** Indexed Slack thread `#devops` regarding deployment failures.
        - **Yesterday:** Updated `Person IS_EXPERT_IN` for `Bob Smith` -> `OAuth2`.
        """)
        
    with tab4:
        st.write("### Knowledge Ingestion Rules")
        st.markdown("""
        When new content is indexed, the system automatically:
        - **Extracts** entities (PERSON, PROJECT, DECISION, etc.) and relationships.
        - **Detects** and flags contradictions with existing knowledge.
        - **Identifies** if a new document supersedes an existing one (e.g., `PRD_v2` supersedes `PRD_v1`).
        - **Tags** time-sensitivity: evergreen vs. time-bound information.
        - **Preserves** decision rationale — capturing the *why*, not just the *what*.
        """)

elif menu == "⚠️ Staleness Monitor":
    st.header("Staleness & Freshness Monitor")
    st.write("Proactively surfacing outdated or potentially incorrect information.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📉 Stale Process Docs (>90 days)")
        st.markdown("""
        - **Runbook: Database Backup** (Last updated: 140 days ago) - *Owner: Charlie Davis*
        - **SOP: Onboarding New Hires** (Last updated: 112 days ago) - *Owner: HR Team*
        - **Workflow: Release Deployment** (Last updated: 95 days ago) - *Owner: DevOps*
        """)
        
    with col2:
        st.subheader("🔗 Broken Links & Deprecated Systems")
        st.markdown("""
        - **Artifact:** `Legacy_API_Guide.md` references deprecated `v1-auth` service.
        - **Decision:** `ADR-015` recommends `Cassandra`, but `Project Orion` uses `PostgreSQL`.
        - **Artifact:** `Frontend_Setup.md` contains 3 broken links to internal Confluence.
        """)

elif menu == "🚧 Knowledge Gaps & Routing":
    st.header("Detected Knowledge Gaps & Expert Routing")
    
    st.subheader("🚧 Knowledge Gaps")
    st.write("Questions and processes that lack sufficient documentation.")
    
    gaps_df = pd.DataFrame({
        "Topic": ["Rollback procedure for K8s", "API rate limiting logic", "Q3 Marketing budget approval"],
        "Detected From": ["Slack #eng-backend", "PRD Review Meeting", "Finance Inquiry"],
        "Suggested Owner": ["Alice Chen", "Bob Smith", "Diana Prince"],
        "Status": ["Flagged for Documentation", "Flagged for Documentation", "Needs Expert Routing"]
    })
    st.dataframe(gaps_df)
    
    st.subheader("🔍 Expert Routing Queue")
    st.markdown("""
    **Query:** "How does the new caching layer handle invalidations?"  
    **Status:** Exceeds documented knowledge.  
    **Routed to:** `Charlie Davis` (Last activity: 2 days ago on `Project Apollo`).  
    **Context provided to expert:** "User is asking about cache invalidation. Related documents: `ADR-088`, `System Design: Caching`."
    """)