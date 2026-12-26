import { useState } from "react";
import { Link, useNavigate, useSearchParams } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";

export default function Register() {
  const [searchParams] = useSearchParams();
  const staffDefault = searchParams.get("role") === "staff";
  const [form, setForm] = useState({ username: "", email: "", password: "", first_name: "", last_name: "", phone: "", national_id: "", is_staff: staffDefault });
  const [showPassword, setShowPassword] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const { register } = useAuth();
  const { showToast } = useToast();
  const navigate = useNavigate();

  const update = (key, value) => setForm({ ...form, [key]: value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      await register(form);
      showToast(form.is_staff ? "Account created. Staff access starts once an admin approves it." : "Account created successfully.");
      navigate("/dashboard");
    } catch (err) {
      const data = err.response?.data;
      const message = data ? Object.values(data)[0] : "Registration failed.";
      showToast(Array.isArray(message) ? message[0] : message, "error");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="flex min-h-[calc(100vh-4rem)] items-center justify-center px-4 py-16">
      <div className="w-full max-w-md">
        <div className="mb-6 text-center">
          <h1 className="font-display text-2xl font-semibold">Create Account</h1>
          <p className="mt-1 text-sm text-white/50">Join BENFIKA MOTO.PARTS KENYA</p>
        </div>
        <form onSubmit={handleSubmit} className="card space-y-3 p-6">
          <div className="flex gap-3">
            <label className="flex items-center gap-2 text-sm">
              <input type="radio" checked={!form.is_staff} onChange={() => update("is_staff", false)} /> Customer
            </label>
            <label className="flex items-center gap-2 text-sm">
              <input type="radio" checked={form.is_staff} onChange={() => update("is_staff", true)} /> Staff
            </label>
          </div>
          <div className="grid grid-cols-2 gap-3">
            <input required placeholder="First Name" value={form.first_name} onChange={(e) => update("first_name", e.target.value)} className="input-field" />
            <input required placeholder="Last Name" value={form.last_name} onChange={(e) => update("last_name", e.target.value)} className="input-field" />
          </div>
          <input required placeholder="Username" value={form.username} onChange={(e) => update("username", e.target.value)} className="input-field" />
          <input required type="email" placeholder="Email" value={form.email} onChange={(e) => update("email", e.target.value)} className="input-field" />
          <input placeholder="Phone Number" value={form.phone} onChange={(e) => update("phone", e.target.value)} className="input-field" />
          {form.is_staff && (
            <input required placeholder="National ID" value={form.national_id} onChange={(e) => update("national_id", e.target.value)} className="input-field" />
          )}
          <div className="relative">
            <input required type={showPassword ? "text" : "password"} placeholder="Password" value={form.password} onChange={(e) => update("password", e.target.value)} className="input-field pr-16" />
            <button type="button" onClick={() => setShowPassword((s) => !s)} className="absolute right-2 top-1/2 -translate-y-1/2 text-xs text-white/60">
              {showPassword ? "Hide" : "Show"}
            </button>
          </div>
          <button type="submit" disabled={submitting} className="btn-primary mt-1 w-full !py-2.5 disabled:opacity-50">
            {submitting ? "Creating account..." : "Register"}
          </button>
          <p className="pt-1 text-center text-sm text-white/50">
            Already have an account?{" "}
            <Link to="/login" className="text-ember-500 hover:underline">Login</Link>
          </p>
        </form>
      </div>
    </div>
  );
}