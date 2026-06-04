# some of the most common used functiona from Polars library in Python
import polars as pl


# read a csv file
def polars_scan_csv(file_path, schema_overrides=None):
    lazy_df_csv = None
    try:
        lazy_df_csv = pl.scan_csv(file_path, schema_overrides=schema_overrides)
    except Exception as e:
        print(f"POLARS_EXCEPTION: scanning csv file {file_path}, exception: {e}")
    return lazy_df_csv


# read multiple csv files in a list
def polars_scan_csv_multi_files(file_path_lst, schema_overrides=None):
    lazy_df_csv = None
    try:
        lazy_df_csv = pl.scan_csv(file_path_lst, schema_overrides=schema_overrides)
    except Exception as e:
        print(f"POLARS_EXCEPTION: scanning csv files, exception: {e}")
    return lazy_df_csv


# lazy dataframe empty check
def polars_empty_lazy_df_check(lazy_df: pl.LazyFrame) -> bool:
    return lazy_df.limit(1).collect().is_empty()


# lazy dataframe concat
def polars_lazy_df_concat(main_lazy_df, other_lazy_df):
    # check first if any of two of lazy df are empty
    main_df_empty_check = polars_empty_lazy_df_check(main_lazy_df)
    other_df_empty_check = polars_empty_lazy_df_check(other_lazy_df)
    # if either of them are empty
    if main_df_empty_check or other_df_empty_check:
        # return the main lazy df without doing anything
        print(f"POLARS_WARNING: returning lazy df without any concatenation for main and other df")
        return main_df_empty_check
    # below will concat other_lazy_df into main_lazy_df
    return pl.concat([main_lazy_df, other_lazy_df])


# lazy dataframe override columns with a single default value
def polars_lazy_df_override_col_vals(lazy_pl_df, columns_lst, default_value) -> pl.LazyFrame:
    # add a check to do operation only when both column_lst and lazy_pl_df is not empty
    lazy_df_check = polars_empty_lazy_df_check(lazy_pl_df)
    if len(columns_lst) == 0 or lazy_df_check:
        # return the lazy_pl_df without doing anything
        print(f"POLARS_WARNING: returning lazy df without any override updates")
        return lazy_pl_df
    return lazy_pl_df.with_columns(
        [
            pl.lit(default_value).alias(col)
            for col in lazy_pl_df.columns if col in columns_lst
        ]
    )
        

# lazy dataframe add a new column
def polars_lazy_df_add_new_col(lazy_pl_df, column_name, default_value=None) -> pl.LazyFrame:
    # add a check to do operation only when both column_name and lazy_pl_df is not empty
    lazy_df_check = polars_empty_lazy_df_check(lazy_pl_df)
    if not column_name or lazy_df_check:
        # return the lazy_pl_df without doing anything
        print(f"POLARS_WARNING: returning lazy df without adding new column")
        return lazy_pl_df
    return lazy_pl_df.with_columns(pl.lit(default_value).alias(column_name))


# lazy dataframe sort by columns
def polars_lazy_df_sort_by_columns_order(lazy_pl_df, sort_columns_lst, sort_order_lst) -> pl.LazyFrame:
    
    return lazy_pl_df
