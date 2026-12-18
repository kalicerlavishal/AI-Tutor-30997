function GenAIIllustration() {
  return (
    <div className="genai-illustration" aria-hidden="true">
      <div className="diagram-glow" />
      <svg className="diagram-connectors" viewBox="0 0 560 220" fill="none">
        <path d="M125 110h95m120 0h95" stroke="url(#flow-gradient)" strokeWidth="2" />
        <path d="m211 104 9 6-9 6m123-12-9 6 9 6" stroke="#9EA9FF" strokeWidth="2" />
        <defs>
          <linearGradient id="flow-gradient" x1="125" y1="110" x2="435" y2="110">
            <stop stopColor="#64D9E8" stopOpacity=".4" />
            <stop offset=".5" stopColor="#A394FF" />
            <stop offset="1" stopColor="#64D9E8" stopOpacity=".4" />
          </linearGradient>
        </defs>
      </svg>
      <div className="pipeline-card prompt-card">
        <span className="pipeline-label">YOUR PROMPT</span>
        <strong>Explain how RAG works</strong>
        <div className="prompt-tags">
          <span>context</span><span>question</span>
        </div>
      </div>
      <div className="model-core">
        <div className="model-ring">
          <svg viewBox="0 0 72 72" fill="none">
            <path d="M17 23 35 14l20 12v20L36 58 17 47V23Z" stroke="currentColor" strokeWidth="1.5" />
            <path d="m17 23 19 11 19-8M36 34v24m0-24 19 12M26 18l19 11v22M45 18 26 29v22" stroke="currentColor" strokeOpacity=".7" strokeWidth="1.2" />
            <circle cx="17" cy="23" r="3" fill="#68D8E8" />
            <circle cx="35" cy="14" r="3" fill="#AA9AFF" />
            <circle cx="55" cy="26" r="3" fill="#68D8E8" />
            <circle cx="55" cy="46" r="3" fill="#AA9AFF" />
            <circle cx="36" cy="58" r="3" fill="#68D8E8" />
            <circle cx="17" cy="47" r="3" fill="#AA9AFF" />
            <circle cx="36" cy="34" r="4" fill="white" />
          </svg>
        </div>
        <span>FOUNDATION MODEL</span>
      </div>
      <div className="pipeline-card response-card">
        <span className="pipeline-label">GENERATED RESPONSE</span>
        <span className="response-line response-line-long" />
        <span className="response-line" />
        <span className="response-line response-line-short" />
        <span className="response-spark">✦</span>
      </div>
      <div className="topic-chips">
        <span>LLMs</span><span>Prompt design</span><span>RAG</span><span>AI agents</span>
      </div>
    </div>
  )
}

export default GenAIIllustration
