import React from 'react';

function Dashboard({ data }) {
  return (
    <div>
      <h1>Dashboard Overview</h1>
      <p style={{ color: '#64748b' }}>Course Layout: {data.student_info.course} | Term Session: Semester {data.student_info.sem}</p>
      
      <div style={{
        padding: '30px', 
        borderRadius: '12px', 
        color: 'white', 
        backgroundColor: data.finances.balance > 0 ? '#dc2626' : '#15803d', 
        marginTop: '25px', 
        maxWidth: '450px'
      }}>
        <span style={{ textTransform: 'uppercase', fontSize: '11px', letterSpacing: '1px', opacity: 0.9 }}>Actual Outstanding Balance</span>
        <h1 style={{ margin: '10px 0', fontSize: '36px' }}>KES {data.finances.balance.toLocaleString()}</h1>
        <p style={{ fontSize: '13px', opacity: 0.85, margin: 0 }}>
          {data.finances.balance > 0 ? "⚠️ Immediate clearance required to sit upcoming evaluations." : "✅ Your account ledger status is clear!"}
        </p>
      </div>
    </div>
  );
}

export default Dashboard;
