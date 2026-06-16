import { useEffect, useState } from 'react';
import { Terminal, Cpu, Database, Search } from 'lucide-react';
import API from '../utils/api';

export default function AgentLogs() {
  const [logs, setLogs] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedLog, setSelectedLog] = useState<any>(null);
  const [filterAgent, setFilterAgent] = useState('');

  useEffect(() => {
    loadLogs();
  }, []);

  async function loadLogs() {
    try {
      const res = await API.get('/api/logs');
      setLogs(res.data);
      if (res.data.length > 0) {
        setSelectedLog(res.data[0]);
      }
    } catch (err) {
      console.error('Failed to load agent transaction logs:', err);
    } finally {
      setLoading(false);
    }
  }

  const filteredLogs = logs.filter((log) => {
    if (!filterAgent) return true;
    return (
      log.sender_agent.toLowerCase().includes(filterAgent.toLowerCase()) ||
      log.receiver_agent.toLowerCase().includes(filterAgent.toLowerCase()) ||
      log.action.toLowerCase().includes(filterAgent.toLowerCase())
    );
  });

  const formatJSON = (val: string) => {
    try {
      const obj = JSON.parse(val);
      return JSON.stringify(obj, null, 2);
    } catch (e) {
      return val;
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[50vh] space-y-4">
        <div className="w-12 h-12 rounded-full border-t-2 border-brand-500 animate-spin" />
        <p className="text-zinc-500 text-sm">Querying system log history...</p>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      {/* Title */}
      <div>
        <h1 className="text-3xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-100 to-zinc-400 flex items-center gap-3">
          <Terminal className="text-brand-400" />
          Agent Network logs
        </h1>
        <p className="text-zinc-500 text-sm mt-1">
          Auditable telemetry for recruiter inspection: examine background multi-agent transaction steps and structured payloads.
        </p>
      </div>

      {/* Main Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        
        {/* Logs Table (Takes 2 Columns) */}
        <div className="lg:col-span-2 glass-panel p-5 rounded-2xl flex flex-col justify-between h-[650px] overflow-hidden">
          <div className="space-y-4 flex-1 flex flex-col overflow-hidden">
            
            {/* Search/Filter bar */}
            <div className="relative">
              <Search className="absolute left-3.5 top-3.5 text-zinc-500" size={16} />
              <input
                type="text"
                value={filterAgent}
                onChange={(e) => setFilterAgent(e.target.value)}
                className="w-full bg-zinc-950/40 border border-white/5 rounded-xl pl-10 pr-4 py-3 text-xs placeholder-zinc-600 focus:outline-none focus:border-brand-500 transition-colors"
                placeholder="Filter logs by agent, action, or event type..."
              />
            </div>

            {/* Table Headers */}
            <div className="grid grid-cols-12 px-3 py-2 text-[10px] font-bold text-zinc-500 uppercase tracking-wider border-b border-white/5">
              <span className="col-span-3">Source</span>
              <span className="col-span-3">Target</span>
              <span className="col-span-4">Operation</span>
              <span className="col-span-2 text-right">Time</span>
            </div>

            {/* Scrollable list */}
            <div className="flex-1 overflow-y-auto pr-1 space-y-2">
              {filteredLogs.length > 0 ? (
                filteredLogs.map((log) => {
                  const isSelected = selectedLog?.id === log.id;
                  return (
                    <div
                      key={log.id}
                      onClick={() => setSelectedLog(log)}
                      className={`
                        grid grid-cols-12 items-center px-3 py-3 rounded-xl text-xs border transition-all duration-200 cursor-pointer
                        ${isSelected 
                          ? 'bg-brand-500/10 border-brand-500/30 text-white' 
                          : 'bg-zinc-950/20 hover:bg-white/5 border-white/5 text-zinc-300'}
                      `}
                    >
                      <div className="col-span-3 font-mono text-[10px] text-brand-400 font-semibold truncate pr-2">
                        {log.sender_agent}
                      </div>
                      <div className="col-span-3 font-mono text-[10px] text-indigo-400 font-semibold truncate pr-2">
                        {log.receiver_agent}
                      </div>
                      <div className="col-span-4 truncate pr-2 font-medium">
                        {log.action}
                      </div>
                      <div className="col-span-2 text-right text-[10px] text-zinc-500 font-mono">
                        {new Date(log.timestamp).toLocaleTimeString()}
                      </div>
                    </div>
                  );
                })
              ) : (
                <div className="flex flex-col items-center justify-center text-center py-20">
                  <Database size={32} className="text-zinc-800 mb-2" />
                  <p className="text-zinc-600 text-xs">No matching system logs found.</p>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Selected Log JSON Details Panel (Takes 1 Column) */}
        <div className="lg:col-span-1 glass-panel p-5 rounded-2xl h-[650px] flex flex-col justify-between overflow-hidden">
          {selectedLog ? (
            <div className="flex-1 flex flex-col overflow-hidden">
              {/* Header */}
              <div className="border-b border-white/5 pb-3 mb-4 flex items-center gap-2">
                <Cpu size={16} className="text-brand-400" />
                <div>
                  <h3 className="font-bold text-zinc-200 text-sm">Payload Telemetry</h3>
                  <p className="text-[10px] text-zinc-500 mt-0.5">Session ID: {selectedLog.session_id}</p>
                </div>
              </div>

              {/* Data descriptors */}
              <div className="space-y-3 text-[11px] mb-4">
                <div className="flex justify-between border-b border-white/5 pb-2">
                  <span className="text-zinc-500">Timestamp</span>
                  <span className="text-zinc-300 font-mono">{new Date(selectedLog.timestamp).toLocaleString()}</span>
                </div>
                <div className="flex justify-between border-b border-white/5 pb-2">
                  <span className="text-zinc-500">Operation Action</span>
                  <span className="text-brand-300 font-semibold">{selectedLog.action}</span>
                </div>
              </div>

              {/* JSON code block */}
              <div className="flex-1 overflow-hidden flex flex-col space-y-1">
                <span className="text-[9px] font-bold text-zinc-500 uppercase tracking-wider">Payload Structured JSON</span>
                <div className="flex-1 bg-zinc-950/80 border border-white/5 rounded-xl p-3 overflow-auto font-mono text-[9px] text-emerald-400/90 leading-normal selection:bg-emerald-500/20">
                  <pre className="whitespace-pre-wrap">{formatJSON(selectedLog.log_content)}</pre>
                </div>
              </div>

            </div>
          ) : (
            <div className="flex flex-col items-center justify-center text-center h-full">
              <Terminal size={32} className="text-zinc-800 mb-2" />
              <p className="text-zinc-500 text-xs">Select an event block to inspect payload data.</p>
            </div>
          )}
        </div>

      </div>
    </div>
  );
}
