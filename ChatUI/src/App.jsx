import React, { useState, useRef, useEffect } from 'react';
import { 
  Home, 
  MessageCircle, 
  Users, 
  Settings, 
  User, 
  Smile, 
  Paperclip, 
  Send, 
  Phone, 
  Search, 
  MoreHorizontal,
  Reply,
  Heart,
  Trash2
} from 'lucide-react';

import { usersAPI, threadsAPI, messagesAPI } from './api';

const App = () => {
  const [activeChat, setActiveChat] = useState(null);
  const [activeTab, setActiveTab] = useState('chats');
  const [message, setMessage] = useState('');
  const [messages, setMessages] = useState([]);
  const [threads, setThreads] = useState([]);
  const [currentUser, setCurrentUser] = useState(null);
  const [loginUsername, setLoginUsername] = useState('');
  const [loginEmail, setLoginEmail] = useState('');
  const [showLogin, setShowLogin] = useState(true);
  const [loading, setLoading] = useState(false);
  const [joinedThreads, setJoinedThreads] = useState(new Set());
  const [showJoinModal, setShowJoinModal] = useState(false);
  const [threadToJoin, setThreadToJoin] = useState(null);

  const messagesEndRef = useRef(null);

  useEffect(() => {
    if (currentUser) {
      loadThreads();
    }
  }, [currentUser]);

  useEffect(() => {
    if (activeChat !== null) {
      if (joinedThreads.has(activeChat)) {
        loadMessages(activeChat);
        setShowJoinModal(false);
      } else {
        setShowJoinModal(true);
        setThreadToJoin(activeChat);
        setMessages([]);
      }
    }
  }, [activeChat, joinedThreads]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const loadThreads = async () => {
    setLoading(true);
    try {
      const data = await threadsAPI.getAll();
      setThreads(data);
      if (data.length > 0) {
        setActiveChat(data[0].id);
      }
      // Assume user joined all threads initially for demo, or fetch joined threads from API
      setJoinedThreads(new Set(data.map(t => t.id)));
    } catch (error) {
      console.error('Failed to load threads:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadMessages = async (threadId) => {
    setLoading(true);
    try {
      let data = await messagesAPI.getByThread(threadId);
      // Map messages to include user_name from currentUser if user_id matches
      data = data.map(msg => ({
        ...msg,
        user_name: msg.user_name || (msg.user_id === currentUser?.id ? currentUser.username : 'Unknown')
      }));
      setMessages(data);
    } catch (error) {
      console.error('Failed to load messages:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleLogin = async () => {
    if (!loginUsername && !loginEmail) {
      alert('Please enter username or email');
      return;
    }
    setLoading(true);
    try {
      const identifier = loginUsername || loginEmail;
      const user = await usersAPI.login({ identifier });
      setCurrentUser(user);
      setShowLogin(false);
    } catch (error) {
      console.error('Login failed:', error);
      alert('Login failed');
    } finally {
      setLoading(false);
    }
  };

  const handleSendMessage = async () => {
    if (!message.trim() || !currentUser || activeChat === null) return;
    try {
      const newMessage = {
        content: message.trim(),
        thread_id: activeChat,
        user_id: currentUser.id,
      };
      // Optimistically update messages for instant display
      setMessages(prev => [...prev, { ...newMessage, id: Date.now(), created_at: new Date().toISOString(), user_name: currentUser.username || 'You' }]);
      setMessage('');
      await messagesAPI.create(newMessage);
      // Remove loadThreads to prevent resetting activeChat
      // loadThreads();
      loadMessages(activeChat);
    } catch (error) {
      console.error('Failed to send message:', error);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleSendMessage();
    }
  };

  const handleJoinThread = () => {
    if (threadToJoin !== null) {
      // Simulate join thread API call or logic
      setJoinedThreads(prev => new Set(prev).add(threadToJoin));
      setShowJoinModal(false);
    }
  };

  if (showLogin) {
    return (
      <div className="flex items-center justify-center h-screen bg-gray-900 text-white">
        <div className="bg-gray-800 p-8 rounded-lg shadow-lg w-96">
          <h2 className="text-2xl mb-6 text-center">Chat Login / Register</h2>
          <input
            type="text"
            placeholder="Enter username"
            value={loginUsername}
            onChange={(e) => setLoginUsername(e.target.value)}
            className="w-full p-2 mb-4 rounded bg-gray-700 text-white"
          />
          <input
            type="email"
            placeholder="Enter email"
            value={loginEmail}
            onChange={(e) => setLoginEmail(e.target.value)}
            className="w-full p-2 mb-4 rounded bg-gray-700 text-white"
          />
          <button
            onClick={handleLogin}
            disabled={loading}
            className="w-full bg-purple-600 hover:bg-purple-700 p-2 rounded"
          >
            {loading ? 'Logging in...' : 'Login / Register'}
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="flex h-screen bg-gray-900 text-white">
      {/* Sidebar */}
      <div className="w-64 bg-gray-800 p-4 flex flex-col">
        <h1 className="text-xl font-bold mb-4">Chats</h1>
        <div className="flex-1 overflow-y-auto">
          {threads.map((thread) => (
            <div
              key={thread.id}
              onClick={() => setActiveChat(thread.id)}
              className={`p-3 rounded cursor-pointer mb-2 flex items-center ${
                activeChat === thread.id ? 'bg-purple-700 border-l-4 border-lime-400' : 'hover:bg-gray-700'
              }`}
            >
              <p className="font-semibold flex-1">{thread.title}</p>
              <p className="text-sm text-gray-400 truncate">{thread.messages.length} messages</p>
              {joinedThreads.has(thread.id) ? (
                <span className="ml-2 text-lime-400 text-xs font-semibold">Joined</span>
              ) : (
                <span className="ml-2 text-red-400 text-xs font-semibold">Not Joined</span>
              )}
            </div>
          ))}
        </div>
      </div>

      {/* Chat Area */}
      <div className="flex-1 flex flex-col relative">
        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-4">
          {messages.map((msg) => (
            <div
              key={msg.id}
              className={`mb-4 flex flex-col ${
                msg.user_id === currentUser.id ? 'items-end' : 'items-start'
              }`}
            >
              <div className="max-w-xs p-3 rounded-lg bg-gray-700">
                <p className="font-semibold text-sm">{msg.user_name || 'Unknown'}</p>
                <p>{msg.content}</p>
                <p className="text-xs text-gray-400 mt-1">{new Date(msg.created_at).toLocaleString()}</p>
              </div>
            </div>
          ))}
          <div ref={messagesEndRef} />
        </div>

        {/* Message Input */}
        <div className="bg-gray-800 p-4 border-t border-gray-700">
          <div className="flex items-center space-x-3 bg-gray-700 rounded-lg px-4 py-3">
            <button className="text-gray-400 hover:text-white transition-colors">
              <Paperclip size={20} />
            </button>
            <input
              type="text"
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Type a message..."
              className="flex-1 bg-transparent text-white placeholder-gray-400 focus:outline-none"
              disabled={!joinedThreads.has(activeChat)}
            />
            <button className="text-gray-400 hover:text-white transition-colors">
              <Smile size={20} />
            </button>
            <button
              onClick={handleSendMessage}
              disabled={!message.trim() || !joinedThreads.has(activeChat)}
              className={`transition-colors ${
                message.trim() && joinedThreads.has(activeChat)
                  ? 'text-purple-400 hover:text-purple-300'
                  : 'text-gray-500 cursor-not-allowed'
              }`}
            >
              <Send size={20} />
            </button>
          </div>
        </div>

        {/* Join Thread Modal */}
        {showJoinModal && (
          <div className="fixed inset-0 bg-black bg-opacity-70 flex items-center justify-center z-50 backdrop-blur-sm">
            <div className="bg-gray-800 p-6 rounded-lg shadow-lg w-96 text-center">
              <h2 className="text-xl mb-4">Join Thread</h2>
              <p className="mb-6">You need to join this thread to participate.</p>
              <button
                onClick={handleJoinThread}
                className="bg-purple-600 hover:bg-purple-700 text-white px-4 py-2 rounded"
              >
                Join
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default App;
