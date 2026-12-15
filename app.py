import streamlit as st
from pathlib import Path
from graph.workflow import run_kyc_workflow
from utils.document_parser import extract_document_text
from utils.report import build_report

st.set_page_config(page_title="KYC / AML Verification Agent", page_icon="🔎", layout="wide")
st.title("🔎 AI-Powered KYC / AML Document Verification Agent")
st.caption("Local demo MVP • LangGraph workflow • OCR/PDF extraction • Human review")

with st.sidebar:
    st.header("About this demo")
    st.write("This application demonstrates document intake, field extraction, consistency checks, risk flags, and human review.")
    st.warning("Demo only. It is not a legally compliant KYC/AML screening system and does not verify identity against government or sanctions databases.")
    st.write("Use synthetic/test documents. Avoid uploading real identity documents.")

st.subheader("1. Upload customer documents")
col1, col2 = st.columns(2)
with col1:
    id_file = st.file_uploader("Identity document (PDF, PNG, JPG)", type=["pdf", "png", "jpg", "jpeg"], key="id")
with col2:
    address_file = st.file_uploader("Address proof (PDF, PNG, JPG)", type=["pdf", "png", "jpg", "jpeg"], key="address")

st.subheader("2. Customer details (for cross-checking)")
c1, c2, c3 = st.columns(3)
with c1:
    customer_name = st.text_input("Customer full name", placeholder="e.g. Ananya Rao")
with c2:
    customer_dob = st.text_input("Date of birth (optional)", placeholder="DD-MM-YYYY")
with c3:
    customer_address = st.text_input("Declared address (optional)", placeholder="Customer-declared address")

if st.button("Run verification", type="primary", disabled=not (id_file and address_file)):
    with st.spinner("Extracting documents and running the agent workflow..."):
        id_text, id_method = extract_document_text(id_file)
        address_text, address_method = extract_document_text(address_file)
        result = run_kyc_workflow({
            "id_text": id_text,
            "address_text": address_text,
            "customer_name": customer_name,
            "customer_dob": customer_dob,
            "customer_address": customer_address,
            "id_extraction_method": id_method,
            "address_extraction_method": address_method,
        })
        st.session_state["kyc_result"] = result

if "kyc_result" in st.session_state:
    result = st.session_state["kyc_result"]
    st.divider()
    st.subheader("3. Verification results")
    decision = result.get("decision", "MANUAL_REVIEW")
    if decision == "READY_FOR_REVIEW":
        st.success("No major consistency issue detected. Human approval is still required.")
    elif decision == "NEEDS_REVIEW":
        st.warning("Potential mismatch or missing information detected. Human review required.")
    else:
        st.error("High-priority flags detected. Do not automatically approve.")

    m1, m2, m3 = st.columns(3)
    m1.metric("Risk score", f'{result.get("risk_score", 0)}/100')
    m2.metric("Flags", len(result.get("flags", [])))
    m3.metric("Workflow", result.get("workflow_status", "Completed"))

    st.markdown("#### Extracted information")
    st.json(result.get("extracted_fields", {}))
    st.markdown("#### Findings")
    if result.get("flags"):
        for flag in result["flags"]:
            st.write(f"• **{flag['severity']} — {flag['code']}**: {flag['message']}")
    else:
        st.write("No rule-based flags were generated.")

    st.markdown("#### Human review")
    st.info("The agent does not make a final onboarding decision. A reviewer must inspect the original documents and findings.")
    review = st.radio("Reviewer decision", ["Pending", "Approve", "Reject", "Request more information"], horizontal=True)
    reviewer_note = st.text_area("Reviewer notes")
    if st.button("Save review decision"):
        report = build_report(result, review, reviewer_note)
        st.download_button("Download verification report (JSON)", data=report, file_name="kyc_verification_report.json", mime="application/json")
        st.success("Review decision added to the downloadable report. No customer data is sent to an external service.")

    with st.expander("Workflow trace"):
        st.write(result.get("trace", []))
