import streamlit as st
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'DejaVu Sans'
import seaborn as sns
import preprocessor
import helper
import emoji


st.set_page_config(page_title="WhatsApp Chat Analyzer", layout="wide")
st.title("📊 WhatsApp Chat Analyzer")

uploaded_file = st.file_uploader("Choose a WhatsApp chat file (txt format)", type="txt")

if uploaded_file is not None:
    bytes_data = uploaded_file.read()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocess(data)

    st.success("Chat file successfully processed!")

    # Unique user list
    user_list = df['user'].unique().tolist()
    user_list = [user for user in user_list if user != "group_notification"]
    user_list.sort()
    user_list.insert(0, "Overall")

    selected_user = st.sidebar.selectbox("Show analysis for", user_list)
    st.sidebar.markdown("---")

    if st.sidebar.button("Show Analysis"):
        st.header("🔢 Top Statistics")
        num_messages, total_words, media_count, link_count = helper.fetch_status(selected_user, df)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Messages", num_messages)
        col2.metric("Total Words", total_words)
        col3.metric("Media Shared", media_count)
        col4.metric("Links Shared", link_count)

        st.markdown("---")
        st.header("📊 Monthly Timeline")
        timeline = helper.monthly_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(timeline['time'], timeline['message'], color='green')
        plt.xticks(rotation=45)
        plt.tight_layout()
        st.pyplot(fig)

        st.markdown("---")
        st.header("📆 Daily Timeline")
        daily_timeline = helper.daily_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(daily_timeline['only_date'], daily_timeline['message'], color='black')
        plt.xticks(rotation=45)
        plt.tight_layout()
        st.pyplot(fig)

        st.markdown("---")
        st.header("📅 Activity Map")

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Most Busy Day")
            busy_day = helper.week_activity_map(selected_user, df)
            fig, ax = plt.subplots()
            ax.bar(busy_day.index, busy_day.values, color='purple')
            plt.xticks(rotation=45)
            st.pyplot(fig)

        with col2:
            st.subheader("Most Busy Month")
            busy_month = helper.month_activity_map(selected_user, df)
            fig, ax = plt.subplots()
            ax.bar(busy_month.index, busy_month.values, color='orange')
            plt.xticks(rotation=45)
            st.pyplot(fig)

        st.subheader("Weekly Activity Heatmap")
        user_heatmap = helper.activity_heatmap(selected_user, df)
        fig, ax = plt.subplots(figsize=(12, 6))
        sns.heatmap(user_heatmap, ax=ax, cmap="YlGnBu")
        st.pyplot(fig)

        st.markdown("---")
        st.header("👥 Most Active Users")
        if selected_user == "Overall":
            x, new_df = helper.most_busy_users(df)
            fig, ax = plt.subplots()
            ax.bar(x.index, x.values, color='teal')
            plt.xticks(rotation=45)
            st.pyplot(fig)
            st.dataframe(new_df)

        st.markdown("---")
        st.header("☁️ Word Cloud")
        df_wc = helper.create_wordcloud(selected_user, df)
        fig, ax = plt.subplots()
        ax.imshow(df_wc)
        plt.axis("off")
        st.pyplot(fig)

        st.markdown("---")
        st.header("🔠 Most Common Words")
        most_common_df = helper.most_common_words(selected_user, df)
        fig, ax = plt.subplots()
        ax.barh(most_common_df[0], most_common_df[1], color='skyblue')
        plt.xlabel("Frequency")
        plt.tight_layout()
        st.pyplot(fig)

        st.markdown("---")
        st.header("😄 Emoji Analysis")
        emoji_df = helper.emoji_helper(selected_user, df)

        if not emoji_df.empty:
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Top Emojis")
                st.dataframe(emoji_df)

            with col2:
                # ✅ Replace emojis with text like :smile:
                labels = [emoji.demojize(e) for e in emoji_df['emoji'].head(10)]

                fig, ax = plt.subplots()
                ax.pie(emoji_df['count'].head(10), labels=labels, autopct="%0.2f%%")
                st.pyplot(fig)
        else:
            st.write("No emojis found.")
