import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def insert_number(bars, title, x_label):
    for bar in bars.patches:
        height = bar.get_height()
        if height > 0:
            bars.text(
                bar.get_x() + bar.get_width() / 2,
                height / 2,  # or height + 10 to put above
                f'{int(height)}',
                ha='center',
                va='center'
            )
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel('Count')
    plt.show()

def drop_outliers_iqr(df, factor=1.5):
    df_clean = df.copy()
    
    for col in ['age', 'roomservice', 'foodcourt', 'shoppingmall', 'spa', 'vrdeck']:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - factor * IQR
        upper_bound = Q3 + factor * IQR
        
        before = len(df_clean)
        df_clean = df_clean[(df_clean[col] >= lower_bound) & (df_clean[col] <= upper_bound)]
        after = len(df_clean)
        print(f"{col}: removed {before - after} outliers")
    
    return df_clean

def plot_box_outlier(df):
    sns.set(style="whitegrid", palette="Set2")

    x_col = 'transported'
    plot_cols = ['age', 'roomservice', 'foodcourt', 'shoppingmall', 'spa', 'vrdeck']

    ncols = 3
    nrows = 2

    fig, axes = plt.subplots(nrows=nrows, ncols=ncols, figsize=(16, 12))
    axes = axes.flatten()

    for i, col in enumerate(plot_cols[:nrows * ncols]):
        sns.boxplot(x=x_col, y=col, data=df, ax=axes[i], linewidth=1.5, fliersize=3, boxprops=dict(alpha=0.7), color='#fa6820')
        sns.stripplot(x=x_col, y=col, data=df, ax=axes[i], color='black', size=2, alpha=0.3, jitter=True)
        axes[i].set_title(f'{col} by {x_col}', fontsize=14)
        axes[i].set_xlabel(x_col, fontsize=12)
        axes[i].set_ylabel(col, fontsize=12)
        axes[i].tick_params(axis='x', labelrotation=0)

    for j in range(i + 1, len(axes)):
        fig.delaxes(axes[j])
    
    plt.show()

def comparison_plot(df, cols):

    if pd.api.types.is_float_dtype(df[cols]):
        count_data = df.groupby([cols, 'transported']).size().reset_index(name='count')

        sns.scatterplot(
            data=count_data,
            x=cols,
            y='count',
            hue='transported'
        )

        plt.title(f'Count of {cols} vs Transport Status')
        plt.show()
    else:
        plt.figure(figsize=(10, 6))

        # Count categories first so we can size explode properly
        counts = df[cols].value_counts(dropna=False)
        n = len(counts)

        # Make sure explode matches the number of slices
        base_explode = [0, 0.1] if n == 2 else [0, 0.1, 0.2]
        explode = (base_explode + [0] * max(0, n - len(base_explode)))[:n]

        ax = counts.plot.pie(
            explode=explode,
            autopct='%1.1f%%',
            startangle=90,
            ylabel=''  # hide the default y-label
        )

        # Build a readable legend
        handles = ax.patches  # wedges
        labels = [str(lab) for lab in counts.index]
        ax.legend(handles, labels, title=str(cols), loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)

        #plt.tight_layout()
        plt.show()