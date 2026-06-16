import { Component, type ErrorInfo, type ReactNode } from 'react';
import { ShieldAlert, RefreshCw } from 'lucide-react';

interface Props {
  children?: ReactNode;
}

interface State {
  hasError: boolean;
  error: Error | null;
}

export default class ErrorBoundary extends Component<Props, State> {
  public state: State = {
    hasError: false,
    error: null,
  };

  public static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  public componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error('Uncaught React boundary crash:', error, errorInfo);
  }

  public render() {
    if (this.state.hasError) {
      return (
        <div className="min-h-screen bg-dark-950 text-zinc-100 flex items-center justify-center p-6 relative overflow-hidden grid-bg">
          {/* Decorative ambient glowing spheres */}
          <div className="glow-spot w-80 h-80 bg-brand-500/10 top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2" />
          
          <div className="w-full max-w-md glass-panel p-8 rounded-2xl border border-white/5 space-y-6 text-center shadow-2xl card-glow relative z-10">
            <div className="w-12 h-12 rounded-full bg-rose-500/10 border border-rose-500/20 text-rose-400 flex items-center justify-center mx-auto shadow-lg shadow-rose-500/5">
              <ShieldAlert size={22} />
            </div>
            
            <div className="space-y-2">
              <h2 className="text-xl font-bold text-zinc-100">Application Rendering Crash</h2>
              <p className="text-xs text-zinc-400 leading-relaxed">
                An unexpected interface rendering crash occurred. Telemetry has logged this event.
              </p>
              {this.state.error && (
                <div className="mt-3 p-3 bg-zinc-950/80 border border-white/5 rounded-xl text-left font-mono text-[9px] text-rose-400/90 max-h-32 overflow-auto whitespace-pre-wrap">
                  {this.state.error.message}
                  {this.state.error.stack && (
                    <span className="text-zinc-600 block mt-1.5">{this.state.error.stack.split('\n')[1]}</span>
                  )}
                </div>
              )}
            </div>

            <button
              onClick={() => {
                localStorage.removeItem('access_token');
                window.location.href = '/';
              }}
              className="w-full flex items-center justify-center gap-2 py-3 rounded-xl bg-brand-600 hover:bg-brand-500 text-white font-semibold text-xs transition-all duration-200"
            >
              <RefreshCw size={14} />
              Reset Session & Go Home
            </button>
          </div>
        </div>
      );
    }

    return this.props.children;
  }
}
