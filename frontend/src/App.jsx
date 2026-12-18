

import { Navigate, Route, Routes } from "react-router-dom";
import { useAuth } from "./context/AuthContext";
import ProtectedRoute from "./components/ProtectedRoute";
import Navbar from "./components/Navbar";
import Sidebar from "./components/Sidebar";

import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import Profile from "./pages/Profile";
import ResumeAnalyzer from "./pages/ResumeAnalyzer";
import CareerGuidance from "./pages/CareerGuidance";
import Jobs from "./pages/Jobs";
import SkillGap from "./pages/SkillGap";
import Interview from "./pages/Interview";
import Admin from "./pages/Admin";

function PrivateLayout({ children }) {
  return (
    <ProtectedRoute>
      <div className="app-layout">
        <Sidebar />
        <div className="main-area">
          <Navbar />
          <main className="page-content">{children}</main>
        </div>
      </div>
    </ProtectedRoute>
  );
}

export default function App() {
  const { isAuthenticated } = useAuth();

  return (
    <Routes>
      <Route
        path="/"
        element={
          <Navigate
            to={isAuthenticated ? "/dashboard" : "/login"}
            replace
          />
        }
      />

      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />

      <Route
        path="/dashboard"
        element={
          <PrivateLayout>
            <Dashboard />
          </PrivateLayout>
        }
      />

      <Route
        path="/profile"
        element={
          <PrivateLayout>
            <Profile />
          </PrivateLayout>
        }
      />

      <Route
        path="/resume"
        element={
          <PrivateLayout>
            <ResumeAnalyzer />
          </PrivateLayout>
        }
      />

      <Route
        path="/career-guidance"
        element={
          <PrivateLayout>
            <CareerGuidance />
          </PrivateLayout>
        }
      />

      <Route
        path="/jobs"
        element={
          <PrivateLayout>
            <Jobs />
          </PrivateLayout>
        }
      />

      <Route
        path="/skill-gap"
        element={
          <PrivateLayout>
            <SkillGap />
          </PrivateLayout>
        }
      />

      <Route
        path="/interview"
        element={
          <PrivateLayout>
            <Interview />
          </PrivateLayout>
        }
      />

      <Route
        path="/admin"
        element={
          <ProtectedRoute adminOnly>
            <div className="app-layout">
              <Sidebar />
              <div className="main-area">
                <Navbar />
                <main className="page-content">
                  <Admin />
                </main>
              </div>
            </div>
          </ProtectedRoute>
        }
      />

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
