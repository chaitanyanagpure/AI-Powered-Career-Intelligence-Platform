import React, { useState, useEffect } from 'react';
import { User, Briefcase, Award, Save, RefreshCw, Camera, Upload, Trash } from 'lucide-react';
import API from '../utils/api';

export default function Profile({ user, onProfileUpdate }: { user: any; onProfileUpdate: (updatedUser: any) => void }) {
  const roleOptions = [
    'Software Engineer',
    'AI Engineer',
    'Machine Learning Engineer',
    'Data Scientist',
    'Product Manager',
    'Business Analyst',
    'Full-Stack Developer',
    'Frontend Engineer',
    'Backend Engineer',
    'DevOps Engineer',
    'MLOps Engineer',
    'Data Engineer',
    'Cloud Engineer',
    'Cybersecurity Analyst',
    'QA Engineer',
    'Mobile Developer',
    'Prompt Engineer',
    'Generative AI Engineer',
    'AI Product Manager',
    'Robotics Engineer',
    'Quantitative Analyst',
    'Other / Custom Role'
  ];

  const experienceOptions = [
    'Internship / Fresher',
    'Entry Level',
    'Mid Level',
    'Senior Level',
    'Lead / Architect'
  ];

  const [fullName, setFullName] = useState(user?.full_name || '');
  const [targetRole, setTargetRole] = useState('Software Engineer');
  const [isCustomRole, setIsCustomRole] = useState(false);
  const [customRoleText, setCustomRoleText] = useState('');
  const [experienceLevel, setExperienceLevel] = useState(user?.experience_level || 'Entry Level');
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState({ text: '', type: '' });

  // Avatar upload states
  const [avatarPreview, setAvatarPreview] = useState('');
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [avatarError, setAvatarError] = useState('');
  const [uploadLoading, setUploadLoading] = useState(false);

  // Helper function to get initials
  const getInitials = (name: string) => {
    if (!name) return 'U';
    const parts = name.trim().split(/\s+/);
    if (parts.length === 1) return parts[0].substring(0, 2).toUpperCase();
    return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
  };

  // Sync state with user data
  useEffect(() => {
    if (user) {
      setFullName(user.full_name || '');
      const userRole = user.target_role || 'Software Engineer';
      const isPredefined = roleOptions.includes(userRole) && userRole !== 'Other / Custom Role';
      
      if (isPredefined) {
        setTargetRole(userRole);
        setIsCustomRole(false);
        setCustomRoleText('');
      } else {
        setTargetRole('Other / Custom Role');
        setIsCustomRole(true);
        setCustomRoleText(userRole);
      }
      setExperienceLevel(user.experience_level || 'Entry Level');

      // Use user.avatar if custom avatar exists
      if (user.avatar && user.avatar.includes('/static/avatars/')) {
        setAvatarPreview(user.avatar);
      } else {
        setAvatarPreview('');
      }
    }
  }, [user]);

  // Handle avatar file input change
  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    // Validate size (max 2MB)
    const maxSize = 2 * 1024 * 1024; // 2MB
    if (file.size > maxSize) {
      setAvatarError('Image is too large. Maximum size allowed is 2MB.');
      setSelectedFile(null);
      return;
    }

    // Validate type
    const allowedTypes = ['image/jpeg', 'image/png', 'image/webp'];
    if (!allowedTypes.includes(file.type)) {
      setAvatarError('Invalid file type. Only JPG, JPEG, PNG, and WEBP are supported.');
      setSelectedFile(null);
      return;
    }

    setAvatarError('');
    setSelectedFile(file);

    // Create local image preview
    const reader = new FileReader();
    reader.onloadend = () => {
      setAvatarPreview(reader.result as string);
    };
    reader.readAsDataURL(file);
  };

  // Handle avatar removal
  const handleRemoveAvatar = async () => {
    setUploadLoading(true);
    setAvatarError('');
    try {
      const res = await API.delete('/api/auth/avatar');
      onProfileUpdate(res.data);
      setAvatarPreview('');
      setSelectedFile(null);
      setMessage({ text: 'Profile photo removed successfully!', type: 'success' });
    } catch (err: any) {
      console.error(err);
      setAvatarError(err.response?.data?.detail || 'Failed to remove profile photo.');
    } finally {
      setUploadLoading(false);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setMessage({ text: '', type: '' });

    const finalRole = isCustomRole ? customRoleText.trim() : targetRole;
    if (isCustomRole && !finalRole) {
      setMessage({ text: 'Please specify your custom target role.', type: 'error' });
      setLoading(false);
      return;
    }

    let updatedUser = user;

    // 1. Upload avatar if selected
    if (selectedFile) {
      const formData = new FormData();
      formData.append('file', selectedFile);
      try {
        const avatarRes = await API.post('/api/auth/avatar', formData, {
          headers: {
            'Content-Type': 'multipart/form-data'
          }
        });
        updatedUser = avatarRes.data;
        setSelectedFile(null); // Clear selected file after successful save
      } catch (err: any) {
        console.error(err);
        setMessage({ 
          text: err.response?.data?.detail || 'Failed to upload profile photo.', 
          type: 'error' 
        });
        setLoading(false);
        return;
      }
    }

    // 2. Sync profile text fields
    try {
      const res = await API.patch('/api/auth/profile', null, {
        params: {
          full_name: fullName,
          target_role: finalRole,
          experience_level: experienceLevel
        }
      });
      // Merge data to ensure frontend gets updated avatar as well as text metrics
      onProfileUpdate({ ...res.data, avatar: updatedUser.avatar });
      setMessage({ text: 'Profile metrics updated successfully!', type: 'success' });
    } catch (err: any) {
      console.error(err);
      setMessage({ 
        text: err.response?.data?.detail || 'Failed to update profile settings.', 
        type: 'error' 
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-8 max-w-2xl mx-auto">
      {/* Title */}
      <div>
        <h1 className="text-3xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-100 to-zinc-400">
          Profile Settings
        </h1>
        <p className="text-zinc-500 text-sm mt-1">
          Customize your career preferences and personal details for AI synchronization.
        </p>
      </div>

      {/* Main card */}
      <form onSubmit={handleSubmit} className="glass-panel p-6 rounded-2xl space-y-6 card-glow">
        
        {/* Status notification messages */}
        {message.text && (
          <div className={`p-4 rounded-xl border text-xs font-semibold ${
            message.type === 'success' 
              ? 'bg-emerald-500/10 border-emerald-500/20 text-emerald-400' 
              : 'bg-rose-500/10 border-rose-500/20 text-rose-400'
          }`}>
            {message.text}
          </div>
        )}

        {/* Profile Photo Upload and Display Section */}
        <div className="flex flex-col sm:flex-row items-center gap-6 pb-6 border-b border-white/5">
          {/* Avatar block with hover edit effect */}
          <div className="relative group cursor-pointer w-20 h-20 rounded-full overflow-hidden border border-white/10 shadow-xl flex-shrink-0">
            {avatarPreview ? (
              <img 
                src={avatarPreview} 
                alt="Avatar Preview" 
                className="w-full h-full object-cover transition-transform duration-300 group-hover:scale-110"
              />
            ) : (
              <div className="w-full h-full bg-gradient-to-tr from-brand-600 to-indigo-600 flex items-center justify-center font-extrabold text-white text-2xl select-none transition-transform duration-300 group-hover:scale-110">
                {getInitials(fullName)}
              </div>
            )}
            
            {/* Hover overlay edit camera icon */}
            <label className="absolute inset-0 bg-black/50 opacity-0 group-hover:opacity-100 transition-opacity duration-200 flex items-center justify-center cursor-pointer">
              <Camera size={18} className="text-white animate-pulse" />
              <input 
                type="file"
                accept=".jpg,.jpeg,.png,.webp"
                onChange={handleFileChange}
                className="hidden"
              />
            </label>
          </div>

          <div className="text-center sm:text-left flex-1 space-y-2">
            <div>
              <h3 className="font-bold text-zinc-200 text-lg leading-tight">{fullName || 'Set Account Name'}</h3>
              <p className="text-xs text-zinc-500 mt-1">Register email: {user?.email}</p>
            </div>
            
            <div className="flex flex-wrap items-center justify-center sm:justify-start gap-2.5">
              <label className="px-3.5 py-1.5 rounded-lg bg-zinc-900 border border-white/5 hover:border-white/10 text-xs font-semibold text-zinc-300 hover:text-white transition-all cursor-pointer flex items-center gap-1.5 shadow-md">
                <Upload size={12} />
                {selectedFile ? 'Change Photo' : 'Upload Image'}
                <input 
                  type="file"
                  accept=".jpg,.jpeg,.png,.webp"
                  onChange={handleFileChange}
                  className="hidden"
                />
              </label>
              
              {((avatarPreview && avatarPreview.includes('/static/avatars/')) || selectedFile) && (
                <button
                  type="button"
                  onClick={handleRemoveAvatar}
                  disabled={uploadLoading}
                  className="px-3.5 py-1.5 rounded-lg bg-rose-500/10 border border-rose-500/15 hover:bg-rose-500/20 text-xs font-semibold text-rose-400 hover:text-rose-300 transition-all flex items-center gap-1.5 shadow-md"
                >
                  <Trash size={12} />
                  Remove Photo
                </button>
              )}
            </div>
            
            {avatarError && (
              <p className="text-[10px] font-semibold text-rose-400">{avatarError}</p>
            )}
            
            {selectedFile && (
              <div className="flex items-center justify-center sm:justify-start gap-2 animate-pulse pt-1">
                <span className="w-1.5 h-1.5 rounded-full bg-brand-400 animate-ping" />
                <p className="text-[10px] text-brand-300 font-medium">
                  Click 'Save Preference Updates' to write your new photo.
                </p>
              </div>
            )}
          </div>
        </div>

        {/* Inputs */}
        <div className="space-y-4">
          
          {/* Full Name */}
          <div className="space-y-1.5">
            <label className="text-xs font-semibold text-zinc-400 flex items-center gap-1.5">
              <User size={14} />
              Full Name
            </label>
            <input 
              type="text" 
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              required
              className="glass-input" 
              placeholder="e.g. John Doe"
            />
          </div>

          {/* Target Role Selector */}
          <div className="space-y-1.5">
            <label className="text-xs font-semibold text-zinc-400 flex items-center gap-1.5">
              <Briefcase size={14} />
              Target Role
            </label>
            <select
              value={targetRole}
              onChange={(e) => {
                const val = e.target.value;
                setTargetRole(val);
                setIsCustomRole(val === 'Other / Custom Role');
              }}
              className="glass-input appearance-none"
            >
              {roleOptions.map((role) => (
                <option key={role} value={role} className="bg-zinc-900 text-zinc-200">
                  {role}
                </option>
              ))}
            </select>
          </div>

          {/* Custom Role Text Field */}
          {isCustomRole && (
            <div className="space-y-1.5 pl-4 border-l border-white/10 animate-fade-in">
              <label className="text-xs font-semibold text-zinc-400">
                Specify Custom Target Role
              </label>
              <input 
                type="text"
                value={customRoleText}
                onChange={(e) => setCustomRoleText(e.target.value)}
                required
                className="glass-input" 
                placeholder="e.g. Generative AI Engineer"
              />
              <p className="text-[10px] text-zinc-500">
                This custom role will be used across all AI agents.
              </p>
            </div>
          )}

          {/* Experience level Selector */}
          <div className="space-y-1.5">
            <label className="text-xs font-semibold text-zinc-400 flex items-center gap-1.5">
              <Award size={14} />
              Experience Level
            </label>
            <select
              value={experienceLevel}
              onChange={(e) => setExperienceLevel(e.target.value)}
              className="glass-input"
            >
              {experienceOptions.map((level) => (
                <option key={level} value={level} className="bg-zinc-900 text-zinc-200">
                  {level}
                </option>
              ))}
            </select>
          </div>
        </div>

        {/* Save button */}
        <button
          type="submit"
          disabled={loading}
          className="w-full flex items-center justify-center gap-2 py-3 rounded-xl bg-brand-600 hover:bg-brand-500 disabled:bg-brand-800 text-white font-semibold text-sm transition-all duration-200 shadow-lg shadow-brand-500/20"
        >
          {loading ? (
            <>
              <RefreshCw size={16} className="animate-spin" />
              Synchronizing profile preferences...
            </>
          ) : (
            <>
              <Save size={16} />
              Save Preference Updates
            </>
          )}
        </button>

      </form>
    </div>
  );
}
