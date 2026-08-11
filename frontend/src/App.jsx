import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
const [file, setFile] = useState(null);
const [result, setResult] = useState(null);
const [loading, setLoading] = useState(false);
const [error, setError] = useState("");


const handleUpload = async () => {
    if (!file) {
        setError("SELECT A CSV FILE FIRST.");
        return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
        const response = await axios.post(
            "http://127.0.0.1:8000/automl",
            formData
        );

        setResult(response.data);
    } catch (err) {
        console.error(err);

        setError(
            err.response?.data?.detail ||
            "ANALYSIS FAILED. CHECK THE BACKEND."
        );
    } finally {
        setLoading(false);
    }
};

const problemType =
    result?.problem?.problem_type;

return (
    <div className="app">

        {/* TOP STATUS */}

        <div className="top-status">
            <span className="status-dot"></span>
            AUTOML INSIGHT ENGINE
        </div>


        {/* HERO */}

        {!result && (
            <main className="hero-wrapper">

                <section className="hero">

                    <div className="hero-content">

                        <div className="eyebrow">
                            AI POWERED MACHINE LEARNING
                        </div>

                        <h1>
                            DROP YOUR
                            <br />
                            DATASET
                        </h1>

                        <p className="hero-description">
                            AND WE'LL ANALYZE IT THE WAY A
                            MACHINE LEARNING ENGINEER WOULD —
                            THEN TRAIN, COMPARE AND EXPLAIN
                            THE BEST MODELS FOR YOU.
                        </p>


                        <label
                            className="upload-zone"
                            htmlFor="dataset-upload"
                        >

                            <span className="upload-icon">
                                +
                            </span>

                            <span>
                                {file
                                    ? file.name
                                    : "SELECT CSV DATASET"}
                            </span>

                            <input
                                id="dataset-upload"
                                type="file"
                                accept=".csv"
                                onChange={(e) => {
                                    setFile(
                                        e.target.files[0]
                                    );
                                    setError("");
                                }}
                            />

                        </label>


                        <button
                            className="analyze-button"
                            onClick={handleUpload}
                            disabled={loading}
                        >

                            {loading
                                ? "ANALYZING..."
                                : "ANALYZE DATASET →"}

                        </button>


                        {error && (
                            <div className="error">
                                {error}
                            </div>
                        )}

                    </div>

                </section>

            </main>
        )}


        {/* RESULTS */}

        {result && (
            <main className="results-page">

                <div className="results-header">

                    <div>
                        <div className="eyebrow">
                            ANALYSIS COMPLETE
                        </div>

                        <h1>
                            DATASET
                            <br />
                            INSIGHTS
                        </h1>
                    </div>

                    <button
                        className="new-analysis"
                        onClick={() => {
                            setResult(null);
                            setFile(null);
                        }}
                    >
                        ← NEW ANALYSIS
                    </button>

                </div>


                {/* PROBLEM */}

                <section className="result-card">

                    <div className="card-label">
                        01 / PROBLEM DETECTION
                    </div>

                    <div className="problem-grid">

                        <div>
                            <span>
                                PROBLEM TYPE
                            </span>

                            <strong>
                                {problemType?.toUpperCase()}
                            </strong>
                        </div>

                        <div>
                            <span>
                                TARGET COLUMN
                            </span>

                            <strong>
                                {result.problem.target_column ||
                                    "NONE"}
                            </strong>
                        </div>

                    </div>

                    <p className="reason">
                        {result.problem.reason}
                    </p>

                </section>


                {/* BEST MODEL */}

                <section className="best-model-card">

                    <div className="card-label">
                        02 / BEST MODEL
                    </div>

                    <h2>
                        {result.best_model}
                    </h2>

                    <div className="model-status">
                        OPTIMAL MODEL SELECTED
                    </div>

                </section>


                {/* CLASSIFICATION */}

                {problemType === "classification" && (
                    <>
                        <section className="result-card">

                            <div className="card-label">
                                03 / PERFORMANCE
                            </div>

                            <div className="metrics">

                                <Metric
                                    title="ACCURACY"
                                    value={
                                        result.metrics?.accuracy
                                    }
                                    percentage
                                />

                                <Metric
                                    title="PRECISION"
                                    value={
                                        result.metrics?.precision
                                    }
                                    percentage
                                />

                                <Metric
                                    title="RECALL"
                                    value={
                                        result.metrics?.recall
                                    }
                                    percentage
                                />

                                <Metric
                                    title="F1 SCORE"
                                    value={
                                        result.metrics?.f1_score
                                    }
                                    percentage
                                />

                            </div>

                        </section>


                        <ModelTable
                            title="04 / MODEL COMPARISON"
                            results={result.all_results}
                            best={result.best_model}
                            type="classification"
                        />
                    </>
                )}


                {/* REGRESSION */}

                {problemType === "regression" && (
                    <>
                        <section className="result-card">

                            <div className="card-label">
                                03 / PERFORMANCE
                            </div>

                            <div className="metrics">

                                <Metric
                                    title="MAE"
                                    value={
                                        result.metrics?.mae
                                    }
                                />

                                <Metric
                                    title="RMSE"
                                    value={
                                        result.metrics?.rmse
                                    }
                                />

                                <Metric
                                    title="R² SCORE"
                                    value={
                                        result.metrics?.r2_score
                                    }
                                />

                            </div>

                        </section>


                        <ModelTable
                            title="04 / MODEL COMPARISON"
                            results={result.all_results}
                            best={result.best_model}
                            type="regression"
                        />
                    </>
                )}


                {/* CLUSTERING */}

                {problemType === "clustering" && (
                    <>
                        <section className="result-card">

                            <div className="card-label">
                                03 / CLUSTER QUALITY
                            </div>

                            <div className="metrics">

                                <Metric
                                    title="SILHOUETTE"
                                    value={
                                        result.metrics?.silhouette_score
                                    }
                                />

                                <Metric
                                    title="DAVIES-BOULDIN"
                                    value={
                                        result.metrics?.davies_bouldin_score
                                    }
                                />

                                <Metric
                                    title="CALINSKI-HARABASZ"
                                    value={
                                        result.metrics?.calinski_harabasz_score
                                    }
                                />

                                <Metric
                                    title="CLUSTERS"
                                    value={
                                        result.metrics?.n_clusters
                                    }
                                />

                            </div>

                        </section>


                        <ModelTable
                            title="04 / CLUSTERING COMPARISON"
                            results={result.all_results}
                            best={result.best_model}
                            type="clustering"
                        />
                    </>
                )}


                {/* AI INSIGHT */}

                <section className="insight-card">

                    <div className="card-label">
                        05 / AI INSIGHT
                    </div>

                    <h2>
                        WHAT THE AI FOUND
                    </h2>

                    <p>
                        {result.ai_insight ||
                            "No AI insight was returned."}
                    </p>

                </section>

            </main>
        )}


        {/* SIDE NAV */}

        <aside className="side-nav">

            <div className="side-item active">
                AI
            </div>

            <div className="side-item">
                ◫
            </div>

            <div className="side-item">
                ◯
            </div>

        </aside>


        {/* FOOTER */}

        <footer>

            <div>
                AUTOML INSIGHT ENGINE
            </div>

            

            <div>
                © 2026 AUTOML INSIGHT ENGINE
            </div>

        </footer>

    </div>
);


}

/* -------------------------------- */
/* METRIC */
/* -------------------------------- */

function Metric({
title,
value,
percentage = false
}) {
if (
value === undefined ||
value === null ||
Number.isNaN(Number(value))
) {
return null;
}


const numericValue = Number(value);

const displayValue = percentage
    ? `${(numericValue * 100).toFixed(1)}%`
    : numericValue.toFixed(3);

return (
    <div className="metric">

        <span>
            {title}
        </span>

        <strong>
            {displayValue}
        </strong>

    </div>
);


}

/* -------------------------------- */
/* MODEL TABLE */
/* -------------------------------- */

function ModelTable({
title,
results,
best,
type
}) {
if (!results || results.length === 0) {
return null;
}


return (
    <section className="result-card">

        <div className="card-label">
            {title}
        </div>

        <div className="table-wrapper">

            <table>

                <thead>

                    {type === "classification" && (
                        <tr>
                            <th>ALGORITHM</th>
                            <th>ACCURACY</th>
                            <th>PRECISION</th>
                            <th>RECALL</th>
                            <th>F1</th>
                        </tr>
                    )}

                    {type === "regression" && (
                        <tr>
                            <th>ALGORITHM</th>
                            <th>MAE ↓</th>
                            <th>RMSE ↓</th>
                            <th>R² ↑</th>
                        </tr>
                    )}

                    {type === "clustering" && (
                        <tr>
                            <th>ALGORITHM</th>
                            <th>SILHOUETTE ↑</th>
                            <th>DAVIES-BOULDIN ↓</th>
                            <th>CALINSKI ↑</th>
                            <th>CLUSTERS</th>
                        </tr>
                    )}

                </thead>


                <tbody>

                    {results.map(
                        (model, index) => (

                            <tr
                                key={index}
                                className={
                                    model.algorithm === best
                                        ? "winner"
                                        : ""
                                }
                            >

                                <td>
                                    <strong>
                                        {model.algorithm}
                                    </strong>
                                </td>


                                {type === "classification" && (
                                    <>
                                        <td>
                                            {formatNumber(
                                                model.accuracy
                                            )}
                                        </td>

                                        <td>
                                            {formatNumber(
                                                model.precision
                                            )}
                                        </td>

                                        <td>
                                            {formatNumber(
                                                model.recall
                                            )}
                                        </td>

                                        <td>
                                            {formatNumber(
                                                model.f1_score
                                            )}
                                        </td>
                                    </>
                                )}


                                {type === "regression" && (
                                    <>
                                        <td>
                                            {formatNumber(
                                                model.mae
                                            )}
                                        </td>

                                        <td>
                                            {formatNumber(
                                                model.rmse
                                            )}
                                        </td>

                                        <td>
                                            {formatNumber(
                                                model.r2_score
                                            )}
                                        </td>
                                    </>
                                )}


                                {type === "clustering" && (
                                    <>
                                        <td>
                                            {formatNumber(
                                                model.silhouette_score
                                            )}
                                        </td>

                                        <td>
                                            {formatNumber(
                                                model.davies_bouldin_score
                                            )}
                                        </td>

                                        <td>
                                            {formatNumber(
                                                model.calinski_harabasz_score
                                            )}
                                        </td>

                                        <td>
                                            {model.n_clusters}
                                        </td>
                                    </>
                                )}

                            </tr>

                        )
                    )}

                </tbody>

            </table>

        </div>

    </section>
);


}

/* -------------------------------- */
/* FORMAT */
/* -------------------------------- */

function formatNumber(value) {
if (
value === undefined ||
value === null
) {
return "-";
}


const numericValue = Number(value);

if (Number.isNaN(numericValue)) {
    return "-";
}

return numericValue.toFixed(3);


}

export default App;
