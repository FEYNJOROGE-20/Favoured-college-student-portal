import {BrowserRouter as Router, Routes, Route} 
from 'react-router-dom';
import Dashboard from './components/Dashboard';
import Academics from './components/Academics';
import Timetable from './components/Timetable';
import Fees from './components/Fees';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Dashboard data={dashboardData} />} />
        <Route path="/academics" element={<Academics data={academicsData} />} />
        <Route path="/timetable" element={<Timetable data={timetableData} />} />
        <Route path="/fees" element={<Fees data={feesData} />} />
      </Routes>
    </Router>
  );
}
export default App;