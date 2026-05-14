"use client"

import { useState } from "react"

export default function Home() {

  const [task, setTask] = useState("")

  const [result, setResult] = useState<any>(null)

  const [loading, setLoading] = useState(false)

  const executeWorkflow = async () => {

    setLoading(true)

    try {

      const response = await fetch(
        `http://127.0.0.1:8000/agent/execute?task=${task}`,
        {
          method: "POST"
        }
      )

      const data = await response.json()

      setResult(data)

    } catch (error) {

      console.error(error)

    }

    setLoading(false)
  }

  return (
    <main className="min-h-screen bg-black text-white p-10">

      <h1 className="text-5xl font-bold mb-2">
        Enterprise AI Evaluation Platform
      </h1>

      <p className="text-zinc-400 mb-10">
        AI workflow orchestration, evaluation and observability system.
      </p>

      {/* Workflow Executor */}

      <div className="bg-zinc-900 border border-zinc-800 rounded-2xl p-6 mb-8">

        <h2 className="text-2xl font-semibold mb-4">
          AI Workflow Executor
        </h2>

        <input
          value={task}
          onChange={(e) => setTask(e.target.value)}
          placeholder="Enter AI workflow task..."
          className="w-full p-4 rounded-xl bg-zinc-800 border border-zinc-700 mb-4 outline-none"
        />

        <button
          onClick={executeWorkflow}
          className="bg-white text-black px-6 py-3 rounded-xl font-semibold hover:bg-zinc-300 transition"
        >
          {loading ? "Executing..." : "Execute Workflow"}
        </button>

      </div>

      {/* Results */}

      {result && (

        <div className="space-y-8">

          {/* Workflow Result */}

          <div className="bg-zinc-900 border border-zinc-800 rounded-2xl p-6">

            <h2 className="text-2xl font-semibold mb-4">
              Workflow Result
            </h2>

            <pre className="text-green-400 overflow-x-auto">
              {JSON.stringify(result.workflow_result, null, 2)}
            </pre>

          </div>

          {/* Evaluation Metrics */}

          <div>

            <h2 className="text-2xl font-semibold mb-4">
              Evaluation Metrics
            </h2>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">

              <MetricCard
                title="Task Success"
                value={result.evaluation.task_success}
              />

              <MetricCard
                title="Tool Usage"
                value={result.evaluation.tool_usage_score}
              />

              <MetricCard
                title="Hallucination Risk"
                value={result.evaluation.hallucination_risk}
              />

              <MetricCard
                title="Overall Score"
                value={result.evaluation.overall_score}
              />

            </div>

          </div>

          {/* Logging */}

          <div className="bg-zinc-900 border border-zinc-800 rounded-2xl p-6">

            <h2 className="text-2xl font-semibold mb-4">
              Execution Logging
            </h2>

            <pre className="text-blue-400 overflow-x-auto">
              {JSON.stringify(result.logging, null, 2)}
            </pre>

          </div>

        </div>

      )}

    </main>
  )
}

function MetricCard({
  title,
  value
}: {
  title: string
  value: any
}) {

  return (

    <div className="bg-zinc-900 border border-zinc-800 rounded-2xl p-6">

      <h3 className="text-zinc-400 mb-2">
        {title}
      </h3>

      <p className="text-3xl font-bold">
        {value}
      </p>

    </div>
  )
}