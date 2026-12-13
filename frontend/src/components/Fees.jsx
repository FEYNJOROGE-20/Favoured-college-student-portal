import React from 'react';

function Fees({ data }) {
  return (
    <div>
      <h1>Fees Management Ledger</h1>
      <div style={{ display: 'flex', gap: '30px', marginTop: '25px' }}>
        
        {/* Left Side: Fee Structure */}
        <div style={{ flex: 1, backgroundColor: 'white', padding: '25px', borderRadius: '12px', boxShadow: '0 1px 3px rgba(0,0,0,0.1)' }}>
          <h3 style={{ borderBottom: '2px solid #f1f5f9', paddingBottom: '10px', marginTop: 0 }}>Invoiced Fee Structure</h3>
          <div style={{ display: 'flex', justifyContent: 'space-between', margin: '12px 0' }}><p style={{margin:0}}>Tuition Allocation:</p><strong>KES {data.structure.tuition.toLocaleString()}</strong></div>
          <div style={{ display: 'flex', justifyContent: 'space-between', margin: '12px 0' }}><p style={{margin:0}}>Library Systems:</p><strong>KES {data.structure.library.toLocaleString()}</strong></div>
          <div style={{ display: 'flex', justifyContent: 'space-between', margin: '12px 0' }}><p style={{margin:0}}>Activities:</p><strong>KES {data.structure.activity.toLocaleString()}</strong></div>
          <hr style={{ borderColor: '#f1f5f9', margin: '15px 0' }}/>
          <div style={{ display: 'flex', justifyContent: 'space-between', color: '#0f172a' }}><strong>Total Billed:</strong><strong>KES {data.finances.billed.toLocaleString()}</strong></div>
        </div>

        {/* Right Side: Payment History Statement */}
        <div style={{ flex: 1.5, backgroundColor: 'white', padding: '25px', borderRadius: '12px', boxShadow: '0 1px 3px rgba(0,0,0,0.1)' }}>
          <h3 style={{ borderBottom: '2px solid #f1f5f9', paddingBottom: '10px', marginTop: 0 }}>Fees Payment Statement</h3>
          <table style={{ width: '100%', borderCollapse: 'collapse', marginTop: '10px' }}>
            <thead>
              <tr style={{ borderBottom: '2px solid #e2e8f0', textAlign: 'left', color: '#475569' }}>
                <th style={{ padding: '8px' }}>Date</th>
                <th>Receipt ID</th>
                <th>Channel</th>
                <th>Credit Value</th>
              </tr>
            </thead>
            <tbody>
              {data.payments.map((p, idx) => (
                <tr key={idx} style={{ borderBottom: '1px solid #f1f5f9' }}>
                  <td style={{ padding: '12px 8px' }}>{p.date}</td>
                  <td><code>{p.receipt}</code></td>
                  <td>{p.method}</td>
                  <td style={{ color: '#16a34a', fontWeight: 'bold' }}>KES {p.amount.toLocaleString()}</td>
                </tr>
              ))}
              {data.payments.length === 0 && (
                <tr>
                  <td colSpan="4" style={{ padding: '20px', textAlign: 'center', color: '#94a3b8' }}>No payment records found.</td>
                </tr>
              )}
            </tbody>
          </table>
        </div>

      </div>
    </div>
  );
}

export default Fees;
