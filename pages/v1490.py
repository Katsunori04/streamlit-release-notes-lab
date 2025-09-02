import streamlit as st
import pandas as pd
from numpy.random import default_rng as rng

st.set_page_config(page_title="v1.49.0 新機能", page_icon="🆕")
st.title("v1.49.0 新機能")

def st_pdf():
    st.header("1. st.pdf")
    st.text("PDFを綺麗に表示できるようになりました。")
    st.pdf("data/Release notes - Streamlit Docs.pdf")  # パスを指定

def dataframe_selections():
    st.header("2. st.dataframe selections")

    explanation = """
    v.1.49.0でcellの値を戻り値として取得できるようになりました。
    > cells (list[tuple[int, str]])  
    選択されたセルを、行の整数位置と列名のタプルで表します。  
    例: 列名 \"col 1\" の最初のセルは (0, \"col 1\") と表されます。  
    ただし、インデックス列のセルは返されません。
    """
    st.markdown(explanation)
    
    df = pd.DataFrame(
        rng(0).standard_normal((12, 5)), columns=["a", "b", "c", "d", "e"]
    )

    event = st.dataframe(
        df,
        key="data",
        on_select="rerun",
        selection_mode=["multi-row", "multi-column", "multi-cell"],  # セル選択モード multi-cell
    )

    event.selection

def metri_sparkline():
    st.header("3. st.metric sparkline")

    explanation = """
    st.metric で sparkline が表示できるようになりました。
    """
    st.markdown(explanation)

    st.metric(
        label="売上高 Area Chart",
        value="1,200",
        delta="+50",
        chart_data=[100, 200, 250, 300, 280, 350],
        chart_type="area",
        help="過去6ヶ月の売上推移"
    )
    
    st.metric(
        label="売上高 Line Chart",
        value="1,200",
        delta="+50",
        chart_data=[100, 200, 250, 300, 280, 350],
        chart_type="line",
        help="過去6ヶ月の売上推移"
    )

    st.metric(
        label="売上高 Bar Chart",
        value="1,200",
        delta="+50",
        chart_data=[100, 200, 250, 300, 280, 350],
        chart_type="bar",
        help="過去6ヶ月の売上推移"
    )

def ListColumn():
    st.header("4. st.data_editor with ListColumn")
    st.markdown("リスト型データを含む DataFrame を編集可能な形式で表示します。v.1.48はListColumnは表示のみでした。")

    # サンプルデータ
    df = pd.DataFrame({
        "ID": [1, 2, 3],
        "Tags": [["AI", "Python"], ["Streamlit"], ["Data", "Viz", "App"]]
    })

    # DataFrame を表示（リストカラムを設定）
    st.data_editor(
        df,
        column_config={
            "Tags": st.column_config.ListColumn(
                "関連タグ",          # ラベル
                help="この列はリスト型データです"
            )
        },
        use_container_width=True
    )

def dir_of_files_upload():
    st.header("5. st.file_uploader with Directory Upload")
    st.markdown("ディレクトリをアップロードできるようになりました。")

    uploaded_files = st.file_uploader("Upload a directory", accept_multiple_files='directory')

    if uploaded_files:
        for uploaded_file in uploaded_files:
            st.write(f"Uploaded file: {uploaded_file.name}")

# 実行順
st_pdf()
dataframe_selections()
metri_sparkline()
ListColumn()
dir_of_files_upload()
