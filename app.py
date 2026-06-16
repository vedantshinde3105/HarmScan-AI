import streamlit as st
from analyzer import analyze_ingredients
from scorer import calculate_score

st.title("HarmScan AI - Food Ingredient Risk Analyzer")

ingredients_input = st.text_area("Enter the list of ingredients (comma separated):")
if st.button("Analyze"):
    if ingredients_input.strip() == "":
        st.warning("Please enter some ingredients.")
    else:
        results = analyze_ingredients(ingredients_input)
        score = calculate_score(results)
        st.metric(f"Risk Score:" , score)
        st.metric("Health Score", score)
        
        for item in results:
            st.write(f"Ingredient: {item['ingredient']}")
            st.write(f"Risk : {item['risk_level']}")
            st.write(f"Category: {item['category']}")
            st.write(f"Reason: {item['reason']}")
            if item['risk_level'] == "safe":
                st.success("This ingredient is considered safe.")
            elif item['risk_level'] == "moderate":
                st.warning("This ingredient has a moderate risk level.")
            elif item['risk_level'] == "high":
                st.error("This ingredient has a high risk level.")
            else:
                st.info("Risk level for this ingredient is unknown.")