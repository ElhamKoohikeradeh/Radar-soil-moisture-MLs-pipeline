# 1. setup
file_path = ...
output_dir = ...

# 2. load
data = load_data(file_path)

# 3. models
models = define_models()

# 4. initialize aggregation
all_results = {alg: {} for alg in models.keys()}

# 5. parcel loop
for parcel_name, df in data.items():
    df = preprocess_data(df)
    if df.empty:
        continue

    X_train, X_test, y_train, y_test = split_data(df, 'VSM')
    results = train_evaluate_models(models, X_train, X_test, y_train, y_test)

    for alg, result in results.items():
        all_results[alg][parcel_name] = result

# 6. plots
generate_combined_scatter_plots(all_results, ...)
generate_algorithm_scatter_plots(all_results, ...)
generate_taylor_diagram(all_results, ...)
generate_legend(...)