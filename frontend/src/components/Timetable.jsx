import React from 'react';

function Timetable({ data }) {
  return (
    <div>
      <h1>Timetables & Campus Events</h1>
      <div style={{ display: 'flex', gap: '30px', marginTop: '25px' }}>
        
        {/* Left Side: Weekly Academic Classes */}
        <div style={{ flex: 2, backgroundColor: 'white', padding: '25px', borderRadius: '12px', boxShadow: '0 1px 3px rgba(0,0,0,0.1)' }}>
          <h3 style={{ borderBottom: '2px solid #f1f5f9', paddingBottom: '10px', marginTop: 0 }}>Academic Schedule Timetable</h3>
          {data.timetable.map((t, i) => (
            <div key={i} style={{ padding: '15px 0', borderBottom: '1px solid #f1f5f9' }}>
              <span style={{ backgroundColor: '#e0f2fe', color: '#0369a1', padding: '3px 8px', borderRadius: '4px', fontSize: '12px', fontWeight: 'bold' }}>{t.day}</span>
              <strong style={{ marginLeft: '10px', fontSize: '16px' }}>{t.name} ({t.code})</strong>
              <p style={{ margin: '6px 0 0 0', color: '#64748b', fontSize: '14px' }}>⏱️ Slot Matrix: {t.time} | 🚪 Location Hall: {t.room}</p>
            </div>
          ))}
          {data.timetable.length === 0 && (
            <p style={{ padding: '20px', textAlign: 'center', color: '#94a3b8' }}>No classes scheduled yet.</p>
          )}
        </div>

        {/* Right Side: Bulletins & Important Notices */}
        <div style={{ flex: 1, backgroundColor: 'white', padding: '25px', borderRadius: '12px', boxShadow: '0 1px 3px rgba(0,0,0,0.1)' }}>
          <h3 style={{ borderBottom: '2px solid #f1f5f9', paddingBottom: '10px', marginTop: 0 }}>Campus Bulletins & Events</h3>
          {data.events.map((e, i) => (
            <div key={i} style={{ marginBottom: '15px', padding: '15px', backgroundColor: '#f8fafc', borderRadius: '8px', borderLeft: '4px solid #38bdf8' }}>
              <h4 style={{ margin: 0, color: '#0f172a' }}>{e.title}</h4>
              <small style={{ color: '#94a3b8' }}>📅 Timeline: {e.date}</small>
              <p style={{ margin: '8px 0 0 0', fontSize: '13px', color: '#475569', lineHeight: 1.5 }}>{e.desc}</p>
            </div>
          ))}
          {data.events.length === 0 && (
            <p style={{ padding: '20px', textAlign: 'center', color: '#94a3b8' }}>No upcoming campus events listed.</p>
          )}
        </div>

      </div>
    </div>
  );
}

export default Timetable;
