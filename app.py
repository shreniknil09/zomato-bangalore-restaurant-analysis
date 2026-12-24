from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# ── Page setup ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Zomato Bangalore Market Entry",
    page_icon="🍽️",
    layout="wide",
)

# ── Palette (matches Power BI dashboard) ─────────────────────────────────────
ZOMATO_RED = "#E23744"
SLATE_DARK = "#1E293B"
SLATE_MUTED = "#64748B"
BAR_NEUTRAL = "#94A3B8"
BORDER = "#E2E8F0"
CARD_BG = "#FFFFFF"
BAND_ORDER = ["Under 300", "300-600", "600-1000", "1000+"]

st.markdown(
    f"""
    <style>
        .block-container {{ padding-top: 1.2rem; padding-bottom: 2rem; }}
        .zomato-strip {{
            height: 6px;
            background: {ZOMATO_RED};
            border-radius: 4px;
            margin-bottom: 0.9rem;
        }}
        .app-title {{
            font-size: 1.85rem;
            font-weight: 700;
            color: {SLATE_DARK};
            margin-bottom: 0.15rem;
        }}
        .app-subtitle {{
            font-size: 0.95rem;
            color: {SLATE_MUTED};
            margin-bottom: 1rem;
        }}
        .kpi-card {{
            background: {CARD_BG};
            border: 1px solid {BORDER};
            border-left: 4px solid {ZOMATO_RED};
            border-radius: 8px;
            padding: 0.85rem 1rem;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
            margin-bottom: 0.75rem;
        }}
        .kpi-label {{
            font-size: 0.8rem;
            font-weight: 600;
            color: {SLATE_MUTED};
            text-transform: uppercase;
            letter-spacing: 0.03em;
        }}
        .kpi-value {{
            font-size: 1.75rem;
            font-weight: 700;
            color: {SLATE_DARK};
            line-height: 1.2;
            margin-top: 0.15rem;
        }}
        .kpi-sub {{
            font-size: 0.78rem;
            color: {SLATE_MUTED};
            margin-top: 0.15rem;
        }}
        .callout {{
            background: {CARD_BG};
            border: 1px solid {BORDER};
            border-left: 4px solid {ZOMATO_RED};
            border-radius: 8px;
            padding: 0.9rem 1.1rem;
            color: {SLATE_DARK};
            margin: 0.6rem 0;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Load processed datasets ──────────────────────────────────────────────────
DATA_DIR = Path(__file__).resolve().parent / "data" / "processed"


@st.cache_data
def load_data():
    restaurants = pd.read_csv(DATA_DIR / "zomato_unique_restaurants.csv")
    areas = pd.read_csv(DATA_DIR / "area_summary.csv")
    cuisines = pd.read_csv(DATA_DIR / "cuisine_summary.csv")
    listings = pd.read_csv(DATA_DIR / "listing_type_summary.csv")
    restaurants["price_band"] = (
        restaurants["price_band"].astype("string").str.strip()
    )
    return restaurants, areas, cuisines, listings


try:
    restaurants, areas, cuisines, listings = load_data()
except FileNotFoundError as exc:
    st.error(f"Missing processed dataset file: {exc}")
    st.stop()


def render_kpi(label: str, value: str, subtext: str):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{subtext}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_chart(fig, height: int = 390):
    fig.update_layout(
        height=height,
        paper_bgcolor=CARD_BG,
        plot_bgcolor=CARD_BG,
        font=dict(family="Segoe UI, sans-serif", color=SLATE_DARK),
        margin=dict(l=12, r=20, t=46, b=16),
        title_font=dict(size=15, color=SLATE_DARK),
    )
    return fig


# ── Header ───────────────────────────────────────────────────────────────────
st.markdown('<div class="zomato-strip"></div>', unsafe_allow_html=True)
st.markdown(
    '<div class="app-title">Zomato Bangalore Restaurant Market Entry</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="app-subtitle">'
    "Interactive analysis of 12,499 unique Bangalore restaurants (deduplicated from 51,717 Zomato listings) "
    "— built to guide location, price band, cuisine, and delivery decisions."
    "</div>",
    unsafe_allow_html=True,
)

# ── Sidebar Filters ──────────────────────────────────────────────────────────
st.sidebar.header("Filter Bangalore Market")

all_locations = sorted(restaurants["location"].dropna().astype(str).unique().tolist())
selected_locations = st.sidebar.multiselect(
    "Location(s)",
    options=all_locations,
    placeholder="All Bangalore locations",
)

available_bands = [
    b for b in BAND_ORDER if b in restaurants["price_band"].dropna().unique().tolist()
]
selected_bands = st.sidebar.multiselect(
    "Price Band (Cost for Two, ₹)",
    options=available_bands,
    default=available_bands,
)

online_choice = st.sidebar.radio(
    "Online Ordering",
    options=["All", "Yes", "No"],
    horizontal=True,
)

max_cost_data = int(restaurants["cost_for_two"].dropna().max())
cost_range = st.sidebar.slider(
    "Cost for Two (₹)",
    min_value=0,
    max_value=max_cost_data,
    value=(0, max_cost_data),
    step=50,
)

min_area_data = int(areas["restaurant_count"].min())
max_area_cap = max(min_area_data + 10, min(150, int(areas["restaurant_count"].max())))
default_min_venues = min(max(20, min_area_data), max_area_cap)
min_venues = st.sidebar.slider(
    "Min Venues per Area (scatter chart)",
    min_value=min_area_data,
    max_value=max_area_cap,
    value=default_min_venues,
    step=5,
)

st.sidebar.markdown("---")
st.sidebar.caption(
    "Unfiltered defaults match the Power BI report "
    "(12,499 unique venues, 3.63 avg rating, 52.6% online ordering, ₹400 median cost)."
)

# Apply filters (keep null cost/band rows when filters are at full defaults)
filtered = restaurants.copy()
if selected_locations:
    filtered = filtered[filtered["location"].isin(selected_locations)]
if len(selected_bands) < len(available_bands):
    filtered = filtered[filtered["price_band"].isin(selected_bands)]
if online_choice != "All":
    filtered = filtered[filtered["online_order"] == online_choice]
if cost_range != (0, max_cost_data):
    filtered = filtered[
        filtered["cost_for_two"].between(cost_range[0], cost_range[1])
    ]

if filtered.empty:
    st.warning("No restaurants match those filters. Try widening your sidebar selections.")
    st.stop()

# ── KPI Row ──────────────────────────────────────────────────────────────────
total_venues = len(filtered)
rated_count = int(filtered["rate"].notna().sum())
avg_rating = filtered["rate"].mean()
online_pct = (filtered["online_order"] == "Yes").mean() * 100
median_cost = filtered["cost_for_two"].median()

k1, k2, k3, k4 = st.columns(4)
with k1:
    render_kpi("Total Restaurants", f"{total_venues:,}", f"{rated_count:,} rated venues")
with k2:
    render_kpi(
        "Avg Rating",
        f"{avg_rating:.2f} / 5" if pd.notna(avg_rating) else "N/A",
        "Unweighted mean of rated venues",
    )
with k3:
    render_kpi("Online Order %", f"{online_pct:.1f}%", "Share accepting delivery orders")
with k4:
    render_kpi(
        "Median Cost (Two)",
        f"₹{median_cost:,.0f}" if pd.notna(median_cost) else "N/A",
        "Typical spend for two people",
    )

# ── Tabs ─────────────────────────────────────────────────────────────────────
tab_overview, tab_planner, tab_explore = st.tabs(
    ["Market Overview", "Entry Planner", "Explore Data & Recommendations"]
)

# ══ TAB 1: Market Overview ══════════════════════════════════════════════════
with tab_overview:
    col_left, col_right = st.columns([1.15, 1])

    with col_left:
        area_qual = areas.dropna(
            subset=["restaurant_count", "avg_rating", "median_cost"]
        ).copy()
        area_qual = area_qual[area_qual["restaurant_count"] >= min_venues]
        if selected_locations:
            area_plot = area_qual[area_qual["location"].isin(selected_locations)]
        else:
            area_plot = area_qual

        if not area_plot.empty:
            fig_scatter = px.scatter(
                area_plot,
                x="restaurant_count",
                y="avg_rating",
                color="median_cost",
                color_continuous_scale=["#93C5FD", "#1E3A8A"],
                hover_name="location",
                hover_data={
                    "restaurant_count": True,
                    "avg_rating": ":.2f",
                    "weighted_rating": ":.2f",
                    "median_cost": ":,.0f",
                    "online_order_pct": ":.1f",
                    "opportunity_score": ":.2f",
                },
                labels={
                    "restaurant_count": "Venue Count (Competition)",
                    "avg_rating": "Average Rating",
                    "median_cost": "Median Cost (₹)",
                },
                title="Area Opportunity: Competition vs. Avg Rating",
            )
            fig_scatter.update_traces(
                marker=dict(size=11, line=dict(width=1, color=CARD_BG))
            )
            if len(area_qual) >= 2:
                med_cnt = area_qual["restaurant_count"].median()
                med_rat = area_qual["avg_rating"].median()
                fig_scatter.add_vline(
                    x=med_cnt, line_dash="dash", line_color=SLATE_MUTED, opacity=0.8
                )
                fig_scatter.add_hline(
                    y=med_rat, line_dash="dash", line_color=SLATE_MUTED, opacity=0.8
                )
            fig_scatter.update_xaxes(showgrid=True, gridcolor="#F1F5F9")
            fig_scatter.update_yaxes(showgrid=True, gridcolor="#F1F5F9")
            st.plotly_chart(style_chart(fig_scatter, 410))
            st.caption(
                "Top-left quadrant = lower competition, above-median rating. "
                "Darker blue dots represent higher median cost for two."
            )
        else:
            st.info(
                f"Selected location(s) have fewer than {min_venues} venues. "
                "Lower 'Min Venues per Area' in the sidebar to plot them."
            )

    with col_right:
        top_cuisines = (
            cuisines.sort_values("restaurant_count", ascending=False)
            .head(12)
            .sort_values("restaurant_count", ascending=True)
        )
        fig_cuisines = px.bar(
            top_cuisines,
            x="restaurant_count",
            y="cuisine",
            orientation="h",
            color="restaurant_count",
            color_continuous_scale=["#FDA4AF", ZOMATO_RED],
            text="restaurant_count",
            hover_data={
                "avg_rating": ":.2f",
                "weighted_rating": ":.2f",
                "median_cost": ":,.0f",
                "restaurant_count": True,
            },
            labels={"restaurant_count": "Venues", "cuisine": ""},
            title="Top 12 Cuisines (City-Wide Totals)",
        )
        fig_cuisines.update_traces(
            texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False
        )
        fig_cuisines.update_coloraxes(showscale=False)
        fig_cuisines.update_xaxes(showticklabels=False, showgrid=False, title=None)
        fig_cuisines.update_yaxes(title=None)
        st.plotly_chart(style_chart(fig_cuisines, 410))
        st.caption(
            "Multi-cuisine venues are counted per cuisine across all of Bangalore "
            "(independent of sidebar location filters)."
        )

    bot_left, bot_right = st.columns([1.45, 1])

    with bot_left:
        pb_df = (
            filtered.dropna(subset=["price_band"])
            .groupby("price_band", as_index=False)
            .agg(
                restaurant_count=("name", "count"),
                avg_rating=("rate", "mean"),
                median_votes=("votes", "median"),
                online_order_pct=("online_order", lambda s: (s == "Yes").mean() * 100),
            )
        )
        if not pb_df.empty:
            pb_df["price_band"] = pd.Categorical(
                pb_df["price_band"], categories=BAND_ORDER, ordered=True
            )
            pb_df = pb_df.dropna(subset=["price_band"]).sort_values("price_band")
            pb_df["share_pct"] = (
                pb_df["restaurant_count"] / pb_df["restaurant_count"].sum() * 100
            )
            fig_price = px.bar(
                pb_df,
                x="price_band",
                y="restaurant_count",
                color="price_band",
                color_discrete_map={
                    "Under 300": BAR_NEUTRAL,
                    "300-600": ZOMATO_RED,
                    "600-1000": BAR_NEUTRAL,
                    "1000+": BAR_NEUTRAL,
                },
                text="restaurant_count",
                hover_data={
                    "share_pct": ":.1f",
                    "avg_rating": ":.2f",
                    "median_votes": ":.0f",
                    "online_order_pct": ":.1f",
                    "price_band": False,
                },
                labels={
                    "price_band": "Price Band (₹)",
                    "restaurant_count": "Venues",
                },
                title="Restaurants by Price Band (Cost for Two, ₹)",
            )
            fig_price.update_traces(
                texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False
            )
            fig_price.update_layout(showlegend=False)
            fig_price.update_yaxes(showticklabels=False, showgrid=False, title=None)
            fig_price.update_xaxes(title=None)
            st.plotly_chart(style_chart(fig_price, 340))
        else:
            st.info("No priced restaurants available for the current filters.")

    with bot_right:
        rated_f = filtered.dropna(subset=["rate"])
        online_df = (
            rated_f[rated_f["online_order"].isin(["Yes", "No"])]
            .groupby("online_order", as_index=False)
            .agg(
                venues=("name", "count"),
                avg_rating=("rate", "mean"),
                median_votes=("votes", "median"),
            )
        )
        if not online_df.empty:
            fig_online = px.bar(
                online_df,
                x="online_order",
                y="median_votes",
                color="online_order",
                color_discrete_map={"Yes": ZOMATO_RED, "No": BAR_NEUTRAL},
                text="median_votes",
                hover_data={
                    "venues": True,
                    "avg_rating": ":.2f",
                    "online_order": False,
                },
                labels={
                    "online_order": "Accepts Online Orders",
                    "median_votes": "Median Votes",
                },
                title="Median Votes: Online Ordering vs. Offline",
            )
            fig_online.update_traces(
                texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False
            )
            fig_online.update_layout(showlegend=False)
            fig_online.update_yaxes(showticklabels=False, showgrid=False, title=None)
            fig_online.update_xaxes(title="Accepts Online Orders")
            st.plotly_chart(style_chart(fig_online, 260))

        top_channels = listings.head(3)
        channel_text = " · ".join(
            f"**{row.listing_type}** ({row.share_pct:.1f}%)"
            for row in top_channels.itertuples()
        )
        st.markdown(
            f'<div class="callout"><b>Channel Mix (51,717 listings):</b><br>{channel_text}</div>',
            unsafe_allow_html=True,
        )

# ══ TAB 2: Entry Planner ════════════════════════════════════════════════════
with tab_planner:
    st.subheader("Find an Entry Area & Check Niche Cuisine Fit")
    max_budget = st.slider(
        "Target Maximum Median Cost for Two (₹)",
        min_value=300,
        max_value=1500,
        value=600,
        step=50,
    )

    area_matches = (
        areas[areas["median_cost"] <= max_budget]
        .sort_values("opportunity_score", ascending=False)
        .copy()
    )

    if area_matches.empty:
        st.info("No areas have a median cost at or below that budget. Raise the slider.")
    else:
        st.markdown(
            f"**Top Opportunity Areas with Median Cost ≤ ₹{max_budget:,}** "
            f"({len(area_matches)} matching areas)"
        )
        display_areas = area_matches[
            [
                "location",
                "restaurant_count",
                "avg_rating",
                "weighted_rating",
                "median_cost",
                "online_order_pct",
                "opportunity_score",
            ]
        ].head(10).rename(
            columns={
                "location": "Location",
                "restaurant_count": "Venues",
                "avg_rating": "Avg Rating",
                "weighted_rating": "Weighted Rating",
                "median_cost": "Median Cost (₹)",
                "online_order_pct": "Online Order %",
                "opportunity_score": "Opportunity Score",
            }
        )
        st.dataframe(display_areas.round(2), hide_index=True)

    st.markdown("#### Local Competition Check: Top 5 Niche High-Rated Cuisines")
    st.caption(
        "Niche cuisines defined as 25–249 Bangalore venues with ≥ 15 rated venues, "
        "ranked by Bayesian-weighted rating."
    )

    area_options = (
        area_matches["location"].tolist()
        if not area_matches.empty
        else areas.sort_values("opportunity_score", ascending=False)["location"].tolist()
    )
    default_idx = (
        area_options.index("Koramangala 3rd Block")
        if "Koramangala 3rd Block" in area_options
        else 0
    )
    target_area = st.selectbox(
        "Inspect neighborhood competition inside:",
        options=area_options,
        index=default_idx,
    )

    area_row = areas[areas["location"] == target_area].iloc[0]
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Existing Venues", int(area_row["restaurant_count"]))
    m2.metric("Area Avg Rating", f"{area_row['avg_rating']:.2f} / 5")
    m3.metric("Area Median Cost", f"₹{area_row['median_cost']:,.0f}")
    m4.metric("Online Order %", f"{area_row['online_order_pct']:.1f}%")

    niche_top5 = (
        cuisines[
            (cuisines["restaurant_count"] >= 25)
            & (cuisines["restaurant_count"] < 250)
            & (cuisines["rated_count"] >= 15)
        ]
        .sort_values("weighted_rating", ascending=False)
        .head(5)
        .copy()
    )

    local_counts = (
        restaurants.loc[restaurants["location"] == target_area, "cuisines"]
        .dropna()
        .astype(str)
        .str.split(",")
        .explode()
        .str.strip()
        .value_counts()
    )
    area_med = float(area_row["median_cost"])
    niche_top5["local_venues"] = niche_top5["cuisine"].map(
        lambda c: int(local_counts.get(c, 0))
    )
    niche_top5["price_fit"] = niche_top5["median_cost"].map(
        lambda cost: "⚠️ Price gap (1.5x+ area median)"
        if cost >= area_med * 1.5
        else "✅ Price aligned"
    )

    st.dataframe(
        niche_top5[
            [
                "cuisine",
                "restaurant_count",
                "weighted_rating",
                "median_cost",
                "local_venues",
                "price_fit",
            ]
        ]
        .rename(
            columns={
                "cuisine": "Cuisine",
                "restaurant_count": "City Venues",
                "weighted_rating": "Weighted Rating",
                "median_cost": "Cuisine Median Cost (₹)",
                "local_venues": f"Venues in {target_area}",
                "price_fit": "Budget Fit Check",
            }
        )
        .round(2),
        hide_index=True,
    )

# ══ TAB 3: Explore Data & Recommendations ══════════════════════════════════
with tab_explore:
    st.subheader("Search Filtered Restaurants")
    search_q = st.text_input(
        "Search by restaurant name or cuisine",
        placeholder="e.g., Koramangala, Mediterranean, Biryani...",
    )
    table_df = filtered.copy()
    if search_q.strip():
        q = search_q.strip()
        mask = table_df["name"].astype(str).str.contains(
            q, case=False, na=False, regex=False
        ) | table_df["cuisines"].astype(str).str.contains(
            q, case=False, na=False, regex=False
        )
        table_df = table_df[mask]

    cols_to_show = [
        "name",
        "location",
        "cuisines",
        "rate",
        "votes",
        "cost_for_two",
        "price_band",
        "online_order",
    ]
    cols_to_show = [c for c in cols_to_show if c in table_df.columns]
    st.caption(
        f"Showing top {min(500, len(table_df)):,} of {len(table_df):,} matching restaurants "
        "(download includes all matching rows)."
    )
    st.dataframe(table_df[cols_to_show].head(500), hide_index=True)

    st.download_button(
        label="Download Filtered CSV",
        data=table_df[cols_to_show].to_csv(index=False).encode("utf-8"),
        file_name="zomato_bangalore_filtered.csv",
        mime="text/csv",
    )

    st.markdown("#### Key Recommendations & Data Limitations")
    rec_col, lim_col = st.columns(2)
    with rec_col:
        st.markdown(
            """
            * **Mid-budget / delivery-first:** **Koramangala 3rd Block** scores highest
              among budget areas (`3.40`, `23` venues, `₹500` median), while **₹600–₹1,000**
              hits peak online ordering (`66.1%`). Adapt high-rated niche cuisines like
              **Mediterranean** or **Asian** into affordable bowl/combo delivery formats
              instead of fine-dining prices.
            * **Higher-capital / dine-in:** **Lavelle Road** (`4.35` score, `4.08` rating,
              `₹1,200` median) aligns directly with `₹1,000–₹1,500` willingness-to-pay for
              Mediterranean, European, Japanese, or Steak.
            * **Day-1 online ordering:** Correlates with **2.4× higher median votes**
              (`72` vs. `30`), and `Delivery` accounts for `50.2%` of all listings.
            """
        )
    with lim_col:
        st.markdown(
            """
            * **No financials or unit economics:** Ratings and votes do not reveal
              commercial rent, food/labor costs, commission fees, order volume, or margins.
            * **Neighborhood spillover:** Koramangala 3rd Block is counted separately from
              adjacent Koramangala blocks; real-world delivery overlap is higher than `23`.
            * **Historical snapshot:** Static dataset rather than live 2026 openings/closures,
              and lower price bands show higher unrated shares (`62.7%` rated in `Under 300`
              vs. `95.7%` in `1000+`).
            """
        )