import pandas as pd
import plotly.express as px
from typing import Optional


def plot_target_distribution(
        df: pd.DataFrame,
        target_col: str,
        title: Optional[str] = None
) -> None:
    """
    Generates and displays an interactive count plot for the target variable's distribution.

    This function uses Plotly Express to create a bar chart showing class counts
    and percentages, allowing for interactive exploration.

    Args:
        df (pd.DataFrame): The pandas DataFrame containing the data.
        target_col (str): The name of the target column.
        title (Optional[str]): Custom title for the plot. If None, a default
                               title is generated.
    """
    # Calculate class counts and percentages
    class_counts = df[target_col].value_counts().reset_index()
    class_counts.columns = [target_col, 'count']
    class_counts['percentage'] = (class_counts['count'] / class_counts['count'].sum() * 100)

    # Determine the plot title
    if title is None:
        title = f'Distribution of Target: {target_col}'

    # Create the interactive bar plot
    fig = px.bar(
        data_frame=class_counts,
        x=target_col,
        y='count',
        text=class_counts['percentage'].apply(lambda x: f'{x:.1f}%'),
        title=title,
        template='plotly_white',  # A clean theme
        color=target_col,  # Optional: color bars by category
        color_discrete_sequence=px.colors.qualitative.Pastel
    )

    # Customize the layout and text
    fig.update_layout(
        title_font_size=20,
        xaxis_title=target_col,
        yaxis_title='Count',
        uniformtext_minsize=8,  # Ensure text is readable
        uniformtext_mode='hide'
    )
    fig.update_traces(textposition='outside')

    # Show the plot
    fig.show()