#pragma once
#include <vector>
#include <mutex>

class RingBuffer {
public:
    explicit RingBuffer(size_t capacity);
    
    void push(const std::vector<double>& data);
    void push(double value);
    std::vector<double> getLatest(size_t count) const;
    std::vector<double> getAll() const;
    void clear();
    size_t size() const;
    size_t capacity() const { return capacity_; }
    
private:
    std::vector<double> buffer_;
    size_t capacity_;
    size_t head_ = 0;
    size_t count_ = 0;
    mutable std::mutex mutex_;
};
