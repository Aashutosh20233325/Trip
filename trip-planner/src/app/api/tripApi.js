import { createApi, fetchBaseQuery } from "@reduxjs/toolkit/query/react";

export const tripApi = createApi({
  reducerPath: "tripApi",
  baseQuery: fetchBaseQuery({ baseUrl: "http://localhost:8001" }),
  endpoints: (builder) => ({
    startSession: builder.mutation({
      query: () => ({
        url: "/start_session",
        method: "POST",
      }),
    }),
    orchestrate: builder.mutation({
      query: ({ session_id, input_text }) => ({
        url: "/orchestrate",
        method: "POST",
        body: { session_id, input_text },
      }),
    }),
  }),
});

export const { useStartSessionMutation, useOrchestrateMutation } = tripApi;
