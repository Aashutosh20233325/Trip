import { configureStore } from "@reduxjs/toolkit";
import { tripApi } from "../app/api/tripApi";

export const store = configureStore({
  reducer: {
    [tripApi.reducerPath]: tripApi.reducer,
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware().concat(tripApi.middleware),
});
