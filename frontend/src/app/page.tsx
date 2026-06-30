"use client";

import React, { useState, useEffect } from 'react';
import { 
  Shield, 
  Activity, 
  AlertTriangle, 
  Terminal, 
  Search, 
  Globe, 
  Lock, 
  ChevronRight,
  RefreshCw
} from 'lucide-react';

export default function SOCDashboard() {
  const [stats, setStats] = useState({ total_logs: 0, unique_ips: 0, alert_count: 0, system_status: "Loading..." });
  const [incidents, setIncidents] = useState([]);
  const [recentLogs, setRecentLogs] = useState([]);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  // Fetch Stats and Logs
  const fetchData = async () => {
    try {
      const statsRes = await fetch('http://localhost:8000/stats');
      const statsData = await statsRes.json();
      setStats(statsData);

      const logsRes = await fetch('http://localhost:8000/logs/recent');
      const logsData = await logsRes.json();
      setRecentLogs(logsData);
    } catch (err) {
      console.error("Failed to connect to backend", err);
    }
  };

  // Run AI Analysis
  const runAnalysis = async () => {
    setIsAnalyzing(true);
    try {
      const res = await fetch('http://localhost:8000/analyze');
      const data = await res.json();
      setIncidents(data.incidents || []);
      fetchData(); // refresh stats
    } catch (err) {
      console.error("Analysis failed", err);
    }
    setIsAnalyzing(false);
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 5000); // Poll every 5s
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="min-h-screen bg-[#0b0e14] text-[#e1e7ef] p-6 font-sans">
      {/* Header */}
      <header className="flex justify-between items-center mb-8 border-b border-gray-800 pb-4">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-cyan-500/10 rounded-lg border border-cyan-500/30">
            <Shield className="text-cyan-400 w-6 h-6" />
          </div>
          <div>
            <h1 className="text-xl font-bold tracking-tight">SOC ASSISTANT <span className="text-cyan-400">PRO</span></h1>
            <p className="text-xs text-gray-400 uppercase tracking-widest">Autonomous Threat Intelligence</p>
          </div>
        </div>
        
        <div className="flex gap-4">
          <button 
            onClick={runAnalysis}
            disabled={isAnalyzing}
            className={`flex items-center gap-2 px-6 py-2.5 rounded-full text-sm font-semibold transition-all ${
              isAnalyzing 
              ? "bg-gray-800 text-gray-500 cursor-not-allowed" 
              : "bg-cyan-600 hover:bg-cyan-500 text-white shadow-lg shadow-cyan-900/20 active:scale-95"
            }`}
          >
            {isAnalyzing ? <RefreshCw className="animate-spin w-4 h-4" /> : <Activity className="w-4 h-4" />}
            {isAnalyzing ? "Analyzing Threats..." : "Run Security Deep-Scan"}
          </button>
        </div>
      </header>

      <main className="grid grid-cols-12 gap-6">
        {/* Left Column: Stats */}
        <div className="col-span-3 space-y-6">
          <StatCard icon={<Terminal />} label="Total Logs" value={stats.total_logs} color="text-cyan-400" />
          <StatCard icon={<Globe />} label="Known IPs" value={stats.unique_ips} color="text-blue-400" />
          <StatCard icon={<AlertTriangle />} label="Active Alerts" value={stats.alert_count} color="text-red-400" />
          
          <div className="bg-[#1a1f29] rounded-xl p-5 border border-gray-800">
            <h3 className="text-xs font-bold text-gray-500 uppercase mb-4">System Status</h3>
            <div className={`text-sm font-bold flex items-center gap-2 ${stats.system_status === "Secure" ? "text-green-400" : "text-red-400"}`}>
              <div className={`w-2 h-2 rounded-full animate-pulse ${stats.system_status === "Secure" ? "bg-green-400" : "bg-red-400"}`} />
              {stats.system_status}
            </div>
          </div>
        </div>

        {/* Middle Column: AI Incidents */}
        <div className="col-span-6 space-y-4">
          <h2 className="text-lg font-bold flex items-center gap-2">
            <Search className="text-gray-400 w-5 h-5" /> 
            AI Threat Analysis 
            {incidents.length > 0 && <span className="bg-red-500/10 text-red-400 text-[10px] px-2 py-0.5 rounded-full border border-red-500/20">{incidents.length} NEW</span>}
          </h2>
          
          {incidents.length === 0 ? (
            <div className="h-64 flex flex-col items-center justify-center border-2 border-dashed border-gray-800 rounded-2xl opacity-50">
              <Lock className="w-12 h-12 mb-4 text-gray-700" />
              <p className="text-sm font-medium text-gray-500">No active threats detected in current cycle</p>
            </div>
          ) : (
            incidents.map((incident: any) => (
              <IncidentCard key={incident.id} incident={incident} />
            ))
          )}
        </div>

        {/* Right Column: Live Feed */}
        <div className="col-span-3 space-y-4">
          <h2 className="text-lg font-bold text-gray-400 uppercase text-[10px] tracking-widest px-2">Raw Log Drip</h2>
          <div className="bg-[#0d1117] rounded-xl border border-gray-800 overflow-hidden text-[10px] font-mono h-[580px]">
            <div className="p-3 bg-gray-900 border-b border-gray-800 text-gray-500">
              [SYSTEM_LOGSTREAM_ACTIVE]
            </div>
            <div className="p-2 space-y-2 overflow-y-auto max-h-[540px]">
              {recentLogs.map((log: any, idx) => (
                <div key={idx} className="border-b border-gray-800/50 pb-2 hover:bg-gray-800/20 transition-colors">
                  <span className="text-gray-600">[{log.timestamp}]</span><br/>
                  <span className={log.event.includes('failed') ? "text-red-400" : "text-green-400"}>{log.event}</span> | 
                  <span className="text-cyan-500"> {log.ip}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

function StatCard({ icon, label, value, color }: any) {
  return (
    <div className="bg-[#1a1f29] rounded-xl p-5 border border-gray-800 hover:border-gray-700 transition-all cursor-default">
      <div className={`p-2 rounded-lg w-fit mb-3 bg-gray-800/50 ${color}`}>
        {React.cloneElement(icon, { size: 18 })}
      </div>
      <p className="text-gray-500 text-xs font-medium uppercase tracking-wider">{label}</p>
      <p className="text-2xl font-bold mt-1">{value}</p>
    </div>
  );
}

function IncidentCard({ incident }: any) {
  const severityColors: any = {
    "High": "border-red-500/50 bg-red-500/5 text-red-400",
    "Medium": "border-orange-500/50 bg-orange-500/5 text-orange-400",
    "Low": "border-cyan-500/50 bg-cyan-500/5 text-cyan-400"
  };

  return (
    <div className={`rounded-2xl border p-5 transition-all animate-in slide-in-from-bottom-4 duration-500 hover:shadow-xl ${severityColors[incident.severity] || "border-gray-800 bg-gray-900"}`}>
      <div className="flex justify-between items-start mb-3">
        <div>
          <span className="text-[10px] font-black uppercase px-2 py-0.5 rounded border mb-2 inline-block">
            {incident.attack_type}
          </span>
          <h3 className="text-lg font-bold text-white">{incident.attack_type} DETECTED</h3>
        </div>
        <div className="text-[10px] font-mono opacity-50 px-2 py-1 bg-black/20 rounded">
          {incident.severity.toUpperCase()} ALERT
        </div>
      </div>
      
      <p className="text-sm text-gray-300 leading-relaxed mb-4 italic">
        "{incident.explanation}"
      </p>

      <div className="bg-black/20 rounded-xl p-4 border border-white/5">
        <h4 className="text-[10px] font-bold text-cyan-400 uppercase mb-2 flex items-center gap-1">
          <ChevronRight size={12} /> Response Directive
        </h4>
        <p className="text-xs font-medium text-white">{incident.action}</p>
      </div>

      <div className="mt-4 flex items-center gap-4 text-[9px] font-mono text-gray-500 border-t border-white/5 pt-3">
        <span>SOURCE: {incident.raw_event.split(' ')[2]}</span>
        <span>ID: {incident.id.toString().slice(0, 8)}</span>
      </div>
    </div>
  );
}
