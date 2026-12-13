import React from 'react';

function Academics({ data }) {
  return (
    <div style={{ backgroundColor: 'white', padding: '25px', borderRadius: '12px', boxShadow: '0 1px 3px rgba(0,0,0,0.1)' }}>
      <h1 style={{ marginTop: 0 }}>Official Grades Transcript</h1>
      <p style={{ color: '#64748b', marginBottom: '20px' }}>Continuous Assessment Tasks (CAT) and Final Examinations tracking ledger.</p>
      
      <table style={{ width: '100%', borderCollapse: 'collapse' }}>
        <thead>
          <tr style={{ backgroundColor: '#f8fafc', borderBottom: '2px solid #e2e8f0', textAlign: 'left', color: '#475569' }}>
            <th style={{ padding: '12px' }}>Unit Code</th>
            <th>Unit Title</th>
            <th>CAT Aggregate (40)</th>
            <th>Final Exam (60)</th>
            <th>Grade Index</th>
          </tr>
        </thead>
        <tbody>
          {data.grades.map((g, i) => (
            <tr key={i} style={{ borderBottom: '1px solid #f1f5f9' }}>
              <td style={{ padding: '14px 12px' }}><code>{g.code}</code></td>
              <td>{g.name}</td>
              <td>{g.cat} / 40</td>
              <td>{g.exam} / 60</td>
              <td><strong style={{ color: '#0284c7', fontSize: '16px' }}>{g.grade}</strong></td>
            </tr>
          ))}
          {data.grades.length === 0 && (
            <tr>
              <td colSpan="5" style={{ padding: '20px', textAlign: 'center', color: '#94a3b8' }}>No examination data published for this student profile yet.</td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}

export default Academics;
