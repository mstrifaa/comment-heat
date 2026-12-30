import streamlit as st
import pandas as pd

st.set_page_config(page_title="Check the heat of discussions", )
st.header("Check the heat of discussion")


with st.form("search_form" """method=POST"""):
    url= st.text_input(
            label= "URL",
            placeholder="paste url of YouTube video"
        )
    searched= st.form_submit_button("Search") #only way to submit a form to server; returns a bool value, True if clicked
    if searched:
        pass
        #call_llm_model


#sample chart
df = pd.DataFrame(
        {
            "quarter": ["Q1", "Q2", "Q3", "Q4"],
            "Revenue": [820, 932, 901, 934],
            "Cost": [500, 610, 550, 700],
        }
    )

#gives little control to user
# st.line_chart(data= df, x= "quarter", y= ["Revenue", "Cost"], x_label= "Quarter")

event = st.echarts_chart(
                {
                    "legend": {"top": 28},
                    "tooltip": {"trigger": "axis"},
                    "toolbox": {
                            "left": 0,
                            "feature": {
                                "magicType": {"type": ["line", "bar"]},
                                "restore": {},
                            },
                        },
                    "dataZoom": [{"type": "inside"}, {"type": "slider"}],
                    "dataset": {"source": df},
                    "xAxis": {"type": "category"},
                    "yAxis": {"type": "value"},
                    "series": [{"type": "line", "selectedMode": "multiple"}, {"type": "bar", "selectedMode": "multiple", "brush": ""}],
                },
                key="category",
                on_select="rerun",
        )
                                                                                                                                                                                                                                                    
st.write(event.selection)                                                                                                                                                                                                                                                   
print(event.selection)

# st.sidebar.header("choose one ")
#st.write(event)

# st.title("🎈 My new app")
# st.write(
#     "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
# )
