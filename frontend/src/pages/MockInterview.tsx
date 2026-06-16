import { useState, useEffect } from 'react';
import { Award, CheckCircle, ShieldAlert, Sparkles, RefreshCw, Send, ChevronRight } from 'lucide-react';
import API from '../utils/api';

export default function MockInterview() {
  const [session, setSession] = useState<any>(null); // current active interview session
  const [questions, setQuestions] = useState<any[]>([]);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [answers, setAnswers] = useState<Record<string, string>>({}); // { question_id: user_text }
  
  const [loading, setLoading] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [feedback, setFeedback] = useState<any>(null); // submission evaluation feedback
  const [, setHistory] = useState<any[]>([]);

  useEffect(() => {
    loadHistory();
  }, []);

  async function loadHistory() {
    try {
      const res = await API.get('/api/interviews/history');
      setHistory(res.data);
      if (res.data.length > 0 && !feedback && !session) {
        // Show latest mock feedback by default
        const latest = res.data[0];
        if (latest.feedback && latest.feedback.length > 0) {
          setFeedback({
            overall_score: latest.score,
            feedbacks: latest.feedback,
            strengths: ["Clear terminology", "STAR method structure used"],
            improvement_suggestions: ["Explain runtime complexities", "Include metrics impact"],
            role: latest.role
          });
        }
      }
    } catch (err) {
      console.error('Failed to load interview logs:', err);
    }
  }

  const handleStartInterview = async () => {
    setLoading(true);
    setFeedback(null);
    setAnswers({});
    setCurrentIdx(0);
    
    try {
      const res = await API.get('/api/interviews/generate');
      setSession(res.data);
      setQuestions(res.data.questions);
    } catch (err) {
      console.error('Failed to generate interview:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleAnswerChange = (val: string) => {
    const qId = questions[currentIdx].id;
    setAnswers({
      ...answers,
      [qId]: val
    });
  };

  const handleNext = () => {
    if (currentIdx < questions.length - 1) {
      setCurrentIdx(currentIdx + 1);
    }
  };

  const handleBack = () => {
    if (currentIdx > 0) {
      setCurrentIdx(currentIdx - 1);
    }
  };

  const handleSubmit = async () => {
    setSubmitting(true);
    
    // Format answers array
    const payload = Object.keys(answers).map((qId) => ({
      question_id: qId,
      answer: answers[qId]
    }));

    try {
      const res = await API.post(`/api/interviews/${session.interview_id}/submit`, payload);
      setFeedback({
        overall_score: res.data.overall_score,
        feedbacks: res.data.feedbacks,
        strengths: res.data.strengths,
        improvement_suggestions: res.data.improvement_suggestions,
        role: session.role
      });
      setSession(null);
      setQuestions([]);
      loadHistory();
    } catch (err) {
      console.error('Failed to submit mock interview answers:', err);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="space-y-8 max-w-4xl mx-auto">
      {/* Title */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-100 to-zinc-400">
            Mock Interview Practice
          </h1>
          <p className="text-zinc-500 text-sm mt-1">
            Rehearse common tech, behavioral, and HR questions generated dynamically by our agent coordinator.
          </p>
        </div>
        {!session && (
          <button 
            onClick={handleStartInterview}
            className="flex items-center gap-1.5 px-4 py-2.5 rounded-lg bg-brand-600 hover:bg-brand-500 text-white font-semibold text-xs transition-all duration-200 shadow-lg shadow-brand-500/20"
          >
            <Sparkles size={14} />
            Start Mock Interview
          </button>
        )}
      </div>

      {loading ? (
        <div className="glass-panel p-12 rounded-2xl flex flex-col items-center justify-center text-center h-80 space-y-4">
          <div className="w-12 h-12 rounded-full border-t-2 border-brand-500 animate-spin" />
          <div>
            <h3 className="font-bold text-zinc-200">Preparing Mock Questions</h3>
            <p className="text-zinc-500 text-xs mt-1 max-w-xs">
              InterviewPrepAgent is generating structured Technical, HR, and Behavioral questions based on your profile target...
            </p>
          </div>
        </div>
      ) : session ? (
        /* QUIZ SCREEN */
        <div className="glass-panel p-6 rounded-2xl space-y-6 card-glow">
          {/* Progress bar */}
          <div className="flex items-center justify-between border-b border-white/5 pb-4">
            <div className="flex items-center gap-2">
              <span className="px-2 py-0.5 rounded bg-brand-500/10 border border-brand-500/20 text-brand-400 font-mono text-[9px] font-bold">
                Q{currentIdx + 1} OF {questions.length}
              </span>
              <span className="text-[10px] text-zinc-400 px-1.5 py-0.5 rounded bg-white/5 font-semibold">
                {questions[currentIdx].type} • {questions[currentIdx].difficulty}
              </span>
            </div>
            <div className="text-zinc-500 text-xs font-semibold">
              Target role: {session.role}
            </div>
          </div>

          {/* Question Text */}
          <div className="space-y-4">
            <h3 className="font-extrabold text-white text-lg leading-snug">
              {questions[currentIdx].question}
            </h3>
            
            {/* Hint box */}
            <p className="p-3 bg-zinc-950/40 border border-white/5 text-[11px] text-zinc-500 rounded-xl leading-relaxed">
              <span className="font-bold text-zinc-400">Hint:</span> {questions[currentIdx].hint}
            </p>

            {/* Answer Input */}
            <textarea
              value={answers[questions[currentIdx].id] || ''}
              onChange={(e) => handleAnswerChange(e.target.value)}
              rows={6}
              className="glass-input text-xs resize-none placeholder-zinc-600"
              placeholder="Provide your professional response here... (Try to mention specific algorithms, metrics, or frameworks where appropriate)"
            />
          </div>

          {/* Wizard Navigation */}
          <div className="flex justify-between items-center pt-4 border-t border-white/5">
            <button
              onClick={handleBack}
              disabled={currentIdx === 0}
              className="px-4 py-2 rounded-lg bg-zinc-900 border border-white/5 text-zinc-400 hover:text-white disabled:opacity-40 text-xs font-semibold"
            >
              Previous
            </button>

            {currentIdx < questions.length - 1 ? (
              <button
                onClick={handleNext}
                className="flex items-center gap-1.5 px-4 py-2 rounded-lg bg-zinc-900 border border-white/5 text-zinc-300 hover:text-white text-xs font-semibold transition-colors"
              >
                Skip / Next
                <ChevronRight size={14} />
              </button>
            ) : (
              <button
                onClick={handleSubmit}
                disabled={submitting}
                className="flex items-center gap-1.5 px-5 py-2.5 rounded-lg bg-brand-600 hover:bg-brand-500 disabled:bg-brand-800 text-white text-xs font-extrabold transition-all duration-200"
              >
                {submitting ? (
                  <>
                    <RefreshCw size={14} className="animate-spin" />
                    Submitting for Grading...
                  </>
                ) : (
                  <>
                    Submit Answers
                    <Send size={14} />
                  </>
                )}
              </button>
            )}
          </div>
        </div>
      ) : feedback ? (
        /* FEEDBACK SCREEN */
        <div className="space-y-6">
          {/* Summary Score Card */}
          <div className="glass-panel p-6 rounded-2xl flex flex-col md:flex-row md:items-center justify-between gap-6 card-glow">
            <div>
              <h2 className="text-xl font-bold text-white">Interview Assessment Feedback</h2>
              <p className="text-xs text-zinc-500 mt-1">Mock session scored by **InterviewPrepAgent**</p>
            </div>
            
            <div className="flex items-center gap-4">
              <div className="relative w-20 h-20 flex items-center justify-center">
                <svg className="w-full h-full transform -rotate-90">
                  <circle cx="40" cy="40" r="34" stroke="rgba(255,255,255,0.05)" strokeWidth="5" fill="transparent" />
                  <circle cx="40" cy="40" r="34" stroke="#eab308" strokeWidth="5" fill="transparent"
                    strokeDasharray={2 * Math.PI * 34}
                    strokeDashoffset={2 * Math.PI * 34 * (1 - feedback.overall_score / 100)}
                  />
                </svg>
                <span className="absolute font-mono text-base font-extrabold text-yellow-400">{feedback.overall_score}%</span>
              </div>
              <div>
                <p className="text-xs text-zinc-400 font-semibold uppercase">Readiness Level</p>
                <p className="text-xs text-zinc-500 mt-0.5">Based on overall grading weights</p>
              </div>
            </div>
          </div>

          {/* Strengths & Weaknesses */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="glass-panel p-5 rounded-2xl space-y-3">
              <h3 className="text-xs font-bold text-emerald-400 uppercase tracking-wider flex items-center gap-1.5">
                <CheckCircle size={14} />
                Interview Strengths
              </h3>
              <ul className="space-y-2">
                {feedback.strengths?.map((str: string, i: number) => (
                  <li key={i} className="text-xs text-zinc-300 pl-4 relative before:absolute before:left-0 before:top-2 before:w-1.5 before:h-1.5 before:bg-emerald-500 before:rounded-full">
                    {str}
                  </li>
                ))}
              </ul>
            </div>

            <div className="glass-panel p-5 rounded-2xl space-y-3">
              <h3 className="text-xs font-bold text-rose-400 uppercase tracking-wider flex items-center gap-1.5">
                <ShieldAlert size={14} />
                Areas to Refine
              </h3>
              <ul className="space-y-2">
                {feedback.improvement_suggestions?.map((imp: string, i: number) => (
                  <li key={i} className="text-xs text-zinc-300 pl-4 relative before:absolute before:left-0 before:top-2 before:w-1.5 before:h-1.5 before:bg-rose-500 before:rounded-full">
                    {imp}
                  </li>
                ))}
              </ul>
            </div>
          </div>

          {/* Detailed Question Review Accordion */}
          <div className="space-y-4">
            <h3 className="font-bold text-zinc-400 text-xs uppercase tracking-wider">Line-by-line Critique</h3>
            {feedback.feedbacks?.map((fb: any, idx: number) => (
              <div key={idx} className="glass-panel p-5 rounded-2xl space-y-4 bg-zinc-950/20 border-white/5">
                <div className="flex items-center justify-between border-b border-white/5 pb-2">
                  <span className="font-bold text-zinc-300 text-xs">Question {fb.question_id} Critique</span>
                  <span className="px-2 py-0.5 rounded bg-yellow-500/10 border border-yellow-500/20 text-yellow-400 font-bold text-[10px]">
                    {fb.score}% Accuracy
                  </span>
                </div>
                
                <div className="space-y-3 text-xs">
                  <div>
                    <span className="font-bold text-zinc-500 uppercase text-[9px] block">Technical Accuracy</span>
                    <p className="text-zinc-300 leading-relaxed mt-0.5">{fb.technical_feedback}</p>
                  </div>
                  <div>
                    <span className="font-bold text-zinc-500 uppercase text-[9px] block">Behavioral Impact</span>
                    <p className="text-zinc-300 leading-relaxed mt-0.5">{fb.behavioral_feedback}</p>
                  </div>
                  <div>
                    <span className="font-bold text-zinc-500 uppercase text-[9px] block">Ideal Response Template</span>
                    <p className="text-zinc-400 italic leading-relaxed mt-0.5 p-2.5 bg-zinc-950/40 rounded-lg">{fb.model_answer}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      ) : (
        /* EMPTY STATE */
        <div className="glass-panel p-12 rounded-2xl flex flex-col items-center justify-center text-center h-[350px]">
          <Award size={48} className="text-zinc-800 mb-3" />
          <h3 className="font-bold text-zinc-300">Start Mock Interview</h3>
          <p className="text-zinc-500 text-xs mt-2 max-w-sm leading-relaxed">
            Ready to test your readiness? Click the button above to start a simulated mock interview for your target role.
          </p>
        </div>
      )}
    </div>
  );
}
