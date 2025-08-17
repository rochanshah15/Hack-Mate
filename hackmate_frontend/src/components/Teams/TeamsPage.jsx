
import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Users, MessageCircle, Plus, Settings, Calendar, Trophy, Star } from 'lucide-react';
import TeamChat from './TeamChat';
import { getAllParticipants, getBestMatches } from '../../api/teamServices';


const statusColors = {
  looking: 'bg-blue-100 text-blue-800 dark:bg-blue-900/30 dark:text-blue-300',
  full: 'bg-green-100 text-green-800 dark:bg-green-900/30 dark:text-green-300',
  inactive: 'bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-300'
};

const TeamsPage = () => {
  const [participants, setParticipants] = useState([]);
  const [bestMatches, setBestMatches] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('participants');

  useEffect(() => {
    const fetchData = async () => {
      setLoading(true);
      const [allRes, matchRes] = await Promise.all([
        getAllParticipants(),
        getBestMatches()
      ]);
      if (allRes.error || matchRes.error) {
        setError(allRes.error || matchRes.error);
      } else {
        setParticipants(allRes.data);
        setBestMatches(matchRes.data);
      }
      setLoading(false);
    };
    fetchData();
  }, []);

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex flex-col md:flex-row md:items-center justify-between"
      >
        <div>
          <h1 className="text-3xl font-bold text-gray-900 dark:text-white">Find Teammates</h1>
          <p className="text-gray-600 dark:text-gray-400 mt-2">
            Discover participants looking for a team and find your best matches
          </p>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        {/* Participants List */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="lg:col-span-1 space-y-4"
        >
          <div className="flex space-x-2 mb-4">
            <button
              className={`px-4 py-2 rounded-lg font-medium text-sm ${activeTab === 'participants' ? 'bg-blue-500 text-white' : 'bg-gray-100 dark:bg-gray-700 text-gray-800 dark:text-gray-300'}`}
              onClick={() => setActiveTab('participants')}
            >
              All Participants
            </button>
            <button
              className={`px-4 py-2 rounded-lg font-medium text-sm ${activeTab === 'matches' ? 'bg-purple-500 text-white' : 'bg-gray-100 dark:bg-gray-700 text-gray-800 dark:text-gray-300'}`}
              onClick={() => setActiveTab('matches')}
            >
              Best Matches
            </button>
          </div>
          {loading ? (
            <div className="text-center py-8 text-gray-500 dark:text-gray-400">Loading...</div>
          ) : error ? (
            <div className="text-center py-8 text-red-500">{error}</div>
          ) : (
            <div className="space-y-4">
              {(activeTab === 'participants' ? participants : bestMatches).map((user) => (
                <motion.div
                  key={user.id}
                  whileHover={{ x: 4 }}
                  className="p-4 rounded-xl border bg-white dark:bg-gray-800 border-gray-200 dark:border-gray-700 hover:shadow-md cursor-pointer"
                >
                  <div className="flex items-center space-x-3 mb-2">
                    <img
                      src={user.profile_picture || 'https://ui-avatars.com/api/?name=' + user.name}
                      alt={user.name}
                      className="w-8 h-8 rounded-full object-cover border-2 border-white dark:border-gray-800"
                    />
                    <div>
                      <h3 className="font-semibold text-gray-900 dark:text-white text-sm">{user.name}</h3>
                      <div className="flex flex-wrap gap-1 mt-1">
                        {user.skills && user.skills.map((skill) => (
                          <span key={skill} className="px-2 py-0.5 bg-blue-100 dark:bg-blue-900/30 text-blue-800 dark:text-blue-300 rounded-full text-xs font-medium">{skill}</span>
                        ))}
                      </div>
                    </div>
                  </div>
                  {/* Show compatibility score for Best Matches tab */}
                  {activeTab === 'matches' && typeof user.compatibility === 'number' && (
                    <div className="flex items-center gap-2 mt-2">
                      <Star className="w-4 h-4 text-yellow-400" />
                      <span className="text-xs font-semibold text-yellow-700 dark:text-yellow-300">Compatibility: {user.compatibility}/100</span>
                    </div>
                  )}
                  {user.mutual_hackathons && user.mutual_hackathons.length > 0 && (
                    <div className="mt-2 text-xs text-purple-600 dark:text-purple-400">
                      Mutual Hackathons: {user.mutual_hackathons.join(', ')}
                    </div>
                  )}
                  {user.mutual_teammates && user.mutual_teammates.length > 0 && (
                    <div className="mt-2">
                      <span className="text-xs font-semibold text-gray-700 dark:text-gray-200">Mutual Teammates:</span>
                      <div className="flex flex-wrap gap-2 mt-1">
                        {user.mutual_teammates.map(teammate => (
                          <div key={teammate.id} className="flex items-center gap-1 px-2 py-1 bg-gray-100 dark:bg-gray-700 rounded-full">
                            <img
                              src={teammate.profile_picture || 'https://ui-avatars.com/api/?name=' + teammate.name}
                              alt={teammate.name}
                              className="w-5 h-5 rounded-full object-cover border border-white dark:border-gray-800"
                            />
                            <span className="text-xs text-gray-800 dark:text-gray-200">{teammate.name}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </motion.div>
              ))}
            </div>
          )}
        </motion.div>

        {/* Team Details (Placeholder for now) */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="lg:col-span-3"
        >
          <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 mb-6 p-6 text-center">
            <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-2">Team Details</h2>
            <p className="text-gray-600 dark:text-gray-400">Select a participant to view more details or invite to your team.</p>
          </div>
        </motion.div>
      </div>
    </div>
  );
};

export default TeamsPage;
