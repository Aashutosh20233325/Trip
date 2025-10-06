import { createApi, fetchBaseQuery } from "@reduxjs/toolkit/query/react";

export const api = createApi({
  reducerPath: "api",
  baseQuery: fetchBaseQuery({ baseUrl: "http://localhost:8000" }), // your backend URL
  endpoints: (builder) => ({
    generateTrip: builder.mutation({
      query: (filters) => ({
        url: "/generate-trip",
        method: "POST",
        body: filters,
      }),
    }),
    getState: builder.query({
      query: (sid) => `/state/${sid}`,
    }),
    updateState: builder.mutation({
      query: ({ sid, state }) => ({
        url: `/state/${sid}`,
        method: "POST",
        body: state,
      }),
    }),
    deleteState: builder.mutation({
      query: (sid) => ({
        url: `/state/${sid}`,
        method: "DELETE",
      }),
    }),
  }),
});

export const {
  useGenerateTripMutation,
  useGetStateQuery,
  useUpdateStateMutation,
  useDeleteStateMutation,
} = api;
