import api from './api';

export const getAllParticipants = async () => {
  return api.safeRequest(() => api.get('/teams/participants/'));
};

export const getBestMatches = async () => {
  return api.safeRequest(() => api.get('/teams/best-matches/'));
};
