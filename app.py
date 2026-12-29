import streamlit as st
import house_service as house
from ollama_client import ask

st.set_page_config(page_title="House Assistant AI", page_icon="🏠", layout="wide")
st.title("🏠 House Assistant AI")
st.caption("Ev görevleri ve simüle cihaz yönetimi")
tasks = house.tasks()
devices = house.devices()
a, b, c = st.columns(3)
a.metric("Bekleyen görev", sum(not t["done"] for t in tasks))
b.metric("Tamamlanan", sum(t["done"] for t in tasks))
c.metric("Açık cihaz", sum(d["enabled"] for d in devices))
task_tab, device_tab, ai_tab = st.tabs(["Görevler", "Cihazlar", "Ollama asistanı"])
with task_tab:
    with st.form("task"):
        name = st.text_input("Görev adı")
        due = st.date_input("Tarih")
        if st.form_submit_button("Görev ekle"):
            try:
                house.add_task(name, due.isoformat())
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
    for t in tasks:
        done = st.checkbox(f"{t['name']} · {t['due']}", value=bool(t["done"]), key=f"task_{t['id']}")
        if done != bool(t["done"]):
            house.set_done(t["id"], done)
            st.rerun()
with device_tab:
    st.info("Cihazlar simülasyondur. Fiziksel ev cihazlarına bağlanmaz.")
    for d in devices:
        enabled = st.toggle(d["name"], value=bool(d["enabled"]), key=f"device_{d['id']}")
        if enabled != bool(d["enabled"]):
            house.set_device(d["id"], enabled)
            st.rerun()
with ai_tab:
    model = st.text_input("Ollama modeli", "qwen2.5:3b")
    url = st.text_input("Ollama adresi", "http://127.0.0.1:11434")
    question = st.text_input("Ev hakkında soru")
    if st.button("Sor") and question.strip():
        try:
            with st.spinner("Ollama yanıtlıyor…"):
                st.write(ask(question, {"tasks": tasks, "devices": devices}, model, url))
        except RuntimeError as exc:
            st.error(str(exc))
