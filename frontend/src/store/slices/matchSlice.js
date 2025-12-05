/**
 * Match Redux slice
 */
import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { matchService } from '../../services/matchService';

export const fetchMatches = createAsyncThunk('matches/fetchMatches', async (filters) => {
    const response = await matchService.getMatches(filters);
    return response;
});

export const fetchMatchDetail = createAsyncThunk('matches/fetchMatchDetail', async (id) => {
    const response = await matchService.getMatchDetail(id);
    return response;
});

export const createMatch = createAsyncThunk('matches/createMatch', async (data) => {
    const response = await matchService.createMatch(data);
    return response;
});

export const joinMatch = createAsyncThunk('matches/joinMatch', async ({ matchId, paymentId }) => {
    const response = await matchService.joinMatch(matchId, paymentId);
    return response;
});

const matchSlice = createSlice({
    name: 'matches',
    initialState: {
        matches: [],
        currentMatch: null,
        loading: false,
        error: null,
    },
    reducers: {
        clearCurrentMatch: (state) => {
            state.currentMatch = null;
        },
    },
    extraReducers: (builder) => {
        builder
            .addCase(fetchMatches.pending, (state) => {
                state.loading = true;
            })
            .addCase(fetchMatches.fulfilled, (state, action) => {
                state.loading = false;
                state.matches = action.payload;
            })
            .addCase(fetchMatches.rejected, (state, action) => {
                state.loading = false;
                state.error = action.error.message;
            })
            .addCase(fetchMatchDetail.fulfilled, (state, action) => {
                state.currentMatch = action.payload;
            })
            .addCase(createMatch.fulfilled, (state, action) => {
                state.matches.unshift(action.payload);
            })
            .addCase(joinMatch.fulfilled, (state, action) => {
                state.currentMatch = action.payload.match;
            });
    },
});

export const { clearCurrentMatch } = matchSlice.actions;
export default matchSlice.reducer;
